"""创建工作区文件整理 Agent。"""

from __future__ import annotations

from pathlib import Path

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend

from src.tools import classify_document

SYSTEM_PROMPT = """你是工作区文件整理 Agent。
目标：整理 sandbox/inbox 中的文本文件。
步骤建议：
1. 列出 inbox 文件
2. 逐个读取内容
3. 调用 classify_document 分类
4. 把整理结果写入 outbox 对应分类目录（可复制内容到新文件）
5. 生成 outbox/index.md，包含「原文件 → 分类 → 新路径」表格
约束：不要离开工作区根目录；用中文输出最终总结。
"""


def create_file_agent(model: str, root_dir: Path):
    """构建带 FilesystemBackend 的整理 Agent。

    Args:
        model: 模型标识。
        root_dir: 沙箱根目录。

    Returns:
        Deep Agent 实例。
    """
    root_dir.mkdir(parents=True, exist_ok=True)
    return create_deep_agent(
        model=model,
        tools=[classify_document],
        system_prompt=SYSTEM_PROMPT,
        backend=FilesystemBackend(root_dir=str(root_dir)),
    )
