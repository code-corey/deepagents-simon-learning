"""M03 CLI：旅行规划。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# 将仓库根目录加入 sys.path，便于导入 shared
_REPO_ROOT = Path(__file__).resolve().parents[3]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from shared.runtime import (
    ensure_repo_on_path,
    last_message_text,
    load_project_env,
    resolve_model,
)

ensure_repo_on_path()

from src.agent_factory import create_trip_agent  # noqa: E402


def build_prompt(city: str, days: int, extra: str) -> str:
    """拼接用户提示词。

    Args:
        city: 城市。
        days: 天数。
        extra: 额外约束。

    Returns:
        完整用户消息。
    """
    base = f"请规划 {city} {days} 日游，输出可执行行程。"
    if extra:
        return f"{base}\n附加要求：{extra}"
    return base


def maybe_save_fallback(text: str, workspace: Path) -> Path:
    """若模型未写文件，则由 CLI 保存摘要，保证小项目有产物。

    Args:
        text: Agent 最终文本。
        workspace: 工作区目录。

    Returns:
        保存路径。
    """
    workspace.mkdir(parents=True, exist_ok=True)
    target = workspace / "itinerary.md"
    if not target.exists():
        target.write_text(
            "# 行程草案（CLI 回退保存）\n\n" + text,
            encoding="utf-8",
        )
    return target


def main() -> int:
    """命令行入口。

    Returns:
        退出码。
    """
    parser = argparse.ArgumentParser(description="M03 Trip Planner")
    parser.add_argument("--city", default="成都")
    parser.add_argument("--days", type=int, default=3)
    parser.add_argument("--once", default="", help="附加要求")
    args = parser.parse_args()

    load_project_env()
    module_dir = Path(__file__).resolve().parents[1]
    workspace = module_dir / "workspace"
    workspace.mkdir(parents=True, exist_ok=True)

    agent = create_trip_agent(resolve_model())
    prompt = build_prompt(args.city, args.days, args.once)
    result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    text = last_message_text(result)
    print(text)
    saved = maybe_save_fallback(text, workspace)
    print(f"\n[已写入] {saved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

