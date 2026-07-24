"""创建 Hello Deep Agent。"""

from __future__ import annotations

from deepagents import create_deep_agent

from src.tools import echo_tool, now_tool

SYSTEM_PROMPT = """你是 Hello Deep Agent 教学助手。
规则：
1. 默认使用中文回答。
2. 当用户要求回显时，必须调用 echo_tool。
3. 当用户询问当前时间时，调用 now_tool。
4. 回答简洁，先给结论再补一句说明。
"""


def create_hello_agent(model: str):
    """构建最小可运行 Deep Agent。

    Args:
        model: provider:model 字符串。

    Returns:
        可 invoke 的 Deep Agent 对象。
    """
    return create_deep_agent(
        model=model,
        tools=[echo_tool, now_tool],
        system_prompt=SYSTEM_PROMPT,
    )
