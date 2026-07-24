"""M07 CLI：人工审批门禁演示。"""

from __future__ import annotations

import argparse
import sys
import uuid
from pathlib import Path

# 将仓库根目录加入 sys.path，便于导入 shared
_REPO_ROOT = Path(__file__).resolve().parents[3]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from langgraph.types import Command

from shared.runtime import (
    ensure_repo_on_path,
    last_message_text,
    load_project_env,
    resolve_model,
)

ensure_repo_on_path()

from src.agent_factory import create_approval_agent  # noqa: E402
from src.tools import configure_workspace  # noqa: E402


def seed_workspace(workspace: Path) -> None:
    """准备演示文件。

    Args:
        workspace: 工作区路径。
    """
    workspace.mkdir(parents=True, exist_ok=True)
    (workspace / "temp_cache.txt").write_text("可删除的临时缓存\n", encoding="utf-8")
    (workspace / "README_KEEP.txt").write_text("请保留此文件\n", encoding="utf-8")


def extract_action_requests(result: object) -> list[dict]:
    """从 interrupt 结果中提取 action_requests。

    Args:
        result: invoke 返回值。

    Returns:
        action 请求列表。
    """
    interrupts = getattr(result, "interrupts", None)
    if not interrupts:
        return []
    value = interrupts[0].value
    if isinstance(value, dict):
        return list(value.get("action_requests") or [])
    return []


def ask_decisions(actions: list[dict]) -> list[dict]:
    """交互式收集审批决策。

    Args:
        actions: 待审批动作列表。

    Returns:
        decisions 列表。
    """
    decisions: list[dict] = []
    for action in actions:
        name = action.get("name")
        args = action.get("args")
        print(f"\n待审批工具: {name}")
        print(f"参数: {args}")
        choice = input("输入 a=批准 / r=拒绝（默认 a）> ").strip().lower() or "a"
        if choice.startswith("r"):
            decisions.append(
                {
                    "type": "reject",
                    "message": f"用户拒绝执行 {name}，请不要重试该动作。",
                }
            )
        else:
            decisions.append({"type": "approve"})
    return decisions


def run_demo() -> None:
    """运行删除+通知的审批演示。"""
    load_project_env()
    module_dir = Path(__file__).resolve().parents[1]
    workspace = module_dir / "workspace"
    seed_workspace(workspace)
    configure_workspace(workspace)

    agent, _ = create_approval_agent(resolve_model())
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    prompt = (
        "请先查看工作区，然后删除 temp_cache.txt，"
        "并通知管理员：临时缓存已按流程清理。"
    )

    result = agent.invoke(
        {"messages": [{"role": "user", "content": prompt}]},
        config=config,
        version="v2",
    )

    # 可能出现多轮中断，循环处理直到结束
    while getattr(result, "interrupts", None):
        actions = extract_action_requests(result)
        if not actions:
            print("收到中断，但无法解析 action_requests，停止。")
            print(result)
            return
        decisions = ask_decisions(actions)
        result = agent.invoke(
            Command(resume={"decisions": decisions}),
            config=config,
            version="v2",
        )

    payload = getattr(result, "value", result)
    print("\n=== 最终结果 ===")
    print(last_message_text(payload))
    print("\n工作区剩余文件:")
    for path in sorted(workspace.glob("*")):
        if path.is_file():
            print(f"- {path.name}")


def main() -> int:
    """命令行入口。

    Returns:
        退出码。
    """
    parser = argparse.ArgumentParser(description="M07 Approval Gate")
    parser.add_argument("--demo", action="store_true", help="运行内置审批演示")
    args = parser.parse_args()
    if not args.demo:
        print("请使用: python -m src.main --demo")
        return 1
    run_demo()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

