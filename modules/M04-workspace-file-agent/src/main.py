"""M04 CLI：整理 sandbox 文件。"""

from __future__ import annotations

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

from src.agent_factory import create_file_agent  # noqa: E402
from src.seed import seed  # noqa: E402


def main() -> int:
    """命令行入口。

    Returns:
        退出码。
    """
    load_project_env()
    module_dir = Path(__file__).resolve().parents[1]
    sandbox = module_dir / "sandbox"
    seed(sandbox)

    agent = create_file_agent(resolve_model(), sandbox)
    prompt = (
        "请整理 inbox 中的全部文本文件：分类、写入 outbox，并生成 outbox/index.md。"
    )
    result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    print(last_message_text(result))
    index = sandbox / "outbox" / "index.md"
    if index.exists():
        print(f"\n[发现索引] {index}")
    else:
        print("\n[提示] 未发现 outbox/index.md，可检查模型是否调用了写文件工具。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

