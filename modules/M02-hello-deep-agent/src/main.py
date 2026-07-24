"""M02 CLI：Hello Deep Agent。"""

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

from src.agent_factory import create_hello_agent  # noqa: E402


def run_once(prompt: str) -> None:
    """单次问答。

    Args:
        prompt: 用户输入。
    """
    load_project_env()
    agent = create_hello_agent(resolve_model())
    result = agent.invoke(
        {"messages": [{"role": "user", "content": prompt}]},
    )
    print(last_message_text(result))


def run_repl() -> None:
    """进入简单交互循环。"""
    load_project_env()
    agent = create_hello_agent(resolve_model())
    print("Hello Deep Agent 已启动。输入空行或 exit 退出。")
    while True:
        try:
            text = input("你> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not text or text.lower() in {"exit", "quit", "q"}:
            break
        result = agent.invoke({"messages": [{"role": "user", "content": text}]})
        print(f"助手> {last_message_text(result)}")


def main() -> int:
    """命令行入口。

    Returns:
        退出码。
    """
    parser = argparse.ArgumentParser(description="M02 Hello Deep Agent")
    parser.add_argument("--once", type=str, default="", help="只跑一轮后退出")
    args = parser.parse_args()
    if args.once:
        run_once(args.once)
    else:
        run_repl()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

