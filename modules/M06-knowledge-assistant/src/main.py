"""M06 CLI：知识助手。"""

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

from src.agent_factory import create_knowledge_agent  # noqa: E402
from src.tools import configure_notes_dir  # noqa: E402


def main() -> int:
    """命令行入口。

    Returns:
        退出码。
    """
    parser = argparse.ArgumentParser(description="M06 Knowledge Assistant")
    parser.add_argument("--once", default="", help="单次任务；为空则进入 REPL")
    args = parser.parse_args()

    load_project_env()
    module_dir = Path(__file__).resolve().parents[1]
    notes_dir = module_dir / "notes"
    configure_notes_dir(notes_dir)
    agent = create_knowledge_agent(resolve_model(), module_dir)

    if args.once:
        result = agent.invoke({"messages": [{"role": "user", "content": args.once}]})
        print(last_message_text(result))
        return 0

    print("Knowledge Assistant 已启动。输入空行或 exit 退出。")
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
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

