"""共享运行时工具：环境加载、模型解析、结果打印。"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from dotenv import load_dotenv


def ensure_repo_on_path() -> Path:
    """把仓库根目录加入 sys.path，便于 import shared。

    Returns:
        仓库根目录路径。
    """
    root = Path(__file__).resolve().parents[1]
    root_str = str(root)
    if root_str not in sys.path:
        sys.path.insert(0, root_str)
    return root


def load_project_env(start: Path | None = None) -> Path | None:
    """从当前目录向上查找并加载最近的 .env。

    Args:
        start: 起始搜索路径，默认当前工作目录。

    Returns:
        成功加载的 .env 路径；未找到则返回 None。
    """
    cursor = (start or Path.cwd()).resolve()
    for path in [cursor, *cursor.parents]:
        candidate = path / ".env"
        if candidate.is_file():
            load_dotenv(candidate, override=False)
            return candidate
    load_dotenv(override=False)
    return None


def resolve_model(default: str = "openai:gpt-4.1-mini") -> str:
    """读取 DEEPAGENTS_MODEL 环境变量，缺失时回退到默认值。

    Args:
        default: 默认模型字符串。

    Returns:
        provider:model 形式的模型标识。
    """
    return os.getenv("DEEPAGENTS_MODEL", default).strip() or default


def last_message_text(result: object) -> str:
    """从 agent.invoke 结果中提取最后一条消息文本。

    Args:
        result: Deep Agent / LangGraph 返回的结果对象或字典。

    Returns:
        可读的文本内容；无法解析时返回 str(result)。
    """
    payload = result
    if hasattr(result, "value"):
        payload = result.value
    if isinstance(payload, dict) and "messages" in payload:
        messages = payload["messages"]
        if messages:
            msg = messages[-1]
            content = getattr(msg, "content", None)
            if content is None and isinstance(msg, dict):
                content = msg.get("content")
            if isinstance(content, list):
                parts: list[str] = []
                for item in content:
                    if isinstance(item, dict) and item.get("type") == "text":
                        parts.append(str(item.get("text", "")))
                    else:
                        parts.append(str(item))
                return "\n".join(parts).strip()
            if content is not None:
                return str(content)
    return str(result)
