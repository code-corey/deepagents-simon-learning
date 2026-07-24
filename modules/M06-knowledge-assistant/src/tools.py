"""知识助手工具。"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from langchain.tools import tool

NOTES_DIR: Path | None = None


def configure_notes_dir(path: Path) -> None:
    """配置笔记输出目录。

    Args:
        path: notes 目录路径。
    """
    global NOTES_DIR
    NOTES_DIR = path
    path.mkdir(parents=True, exist_ok=True)


@tool
def save_note(filename: str, content: str) -> str:
    """把笔记保存到 notes 目录。

    Args:
        filename: 文件名，建议 YYYYMMDD-主题.md。
        content: Markdown 文本。

    Returns:
        保存结果说明。
    """
    if NOTES_DIR is None:
        return "保存失败：notes 目录未配置"
    safe_name = Path(filename).name
    if not safe_name.endswith(".md"):
        safe_name += ".md"
    target = NOTES_DIR / safe_name
    if not content.strip():
        content = f"# 空笔记\n\n生成时间: {datetime.now().isoformat()}\n"
    target.write_text(content, encoding="utf-8")
    return f"已保存: {target}"
