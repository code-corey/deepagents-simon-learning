"""M05 CLI：调研写作流水线。"""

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

from src.agent_factory import create_pipeline_agent  # noqa: E402


def main() -> int:
    """命令行入口。

    Returns:
        退出码。
    """
    parser = argparse.ArgumentParser(description="M05 Research Writer")
    parser.add_argument("--topic", default="Deep Agents 子代理与上下文隔离")
    args = parser.parse_args()

    load_project_env()
    module_dir = Path(__file__).resolve().parents[1]
    workspace = module_dir / "workspace"
    workspace.mkdir(parents=True, exist_ok=True)

    agent = create_pipeline_agent(resolve_model())
    prompt = (
        f"请围绕主题「{args.topic}」完成调研短文。"
        f"最终把 Markdown 写入 article.md，并在回复中给出全文。"
    )
    result = agent.invoke({"messages": [{"role": "user", "content": prompt}]})
    text = last_message_text(result)
    print(text)

    article = workspace / "article.md"
    if not article.exists():
        article.write_text("# 文章（CLI 回退保存）\n\n" + text, encoding="utf-8")
    print(f"\n[文章路径] {article}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

