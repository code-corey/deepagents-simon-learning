"""M02 示例工具集合。"""

from __future__ import annotations

from datetime import datetime, timezone

from langchain.tools import tool


@tool
def echo_tool(text: str) -> str:
    """原样回显输入文本，用于验证工具调用链路是否打通。

    Args:
        text: 需要回显的文本。

    Returns:
        带前缀的回显字符串。
    """
    return f"[echo] {text}"


@tool
def now_tool(timezone_name: str = "UTC") -> str:
    """返回当前时间（简化实现，默认 UTC）。

    Args:
        timezone_name: 时区名称占位，当前示例仅支持 UTC。

    Returns:
        ISO8601 时间字符串。
    """
    if timezone_name.upper() != "UTC":
        return f"当前示例仅实现 UTC，收到: {timezone_name}"
    return datetime.now(timezone.utc).isoformat()
