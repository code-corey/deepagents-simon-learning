"""创建带 HITL 门禁的 Deep Agent。"""

from __future__ import annotations

from deepagents import create_deep_agent
from langgraph.checkpoint.memory import MemorySaver

from src.tools import delete_workspace_file, list_workspace, notify_admin

SYSTEM_PROMPT = """你是运维助手（教学项目）。
1. 先用 list_workspace 查看文件。
2. 按用户要求调用 delete_workspace_file / notify_admin。
3. 用中文简述你做了什么。
注意：删除与通知可能触发人工审批，审批后继续执行。
"""


def create_approval_agent(model: str):
    """构建需要人工审批的 Agent。

    Args:
        model: 模型标识。

    Returns:
        (agent, checkpointer) 元组。
    """
    checkpointer = MemorySaver()
    agent = create_deep_agent(
        model=model,
        tools=[list_workspace, delete_workspace_file, notify_admin],
        system_prompt=SYSTEM_PROMPT,
        interrupt_on={
            "delete_workspace_file": True,
            "notify_admin": {"allowed_decisions": ["approve", "reject"]},
            "list_workspace": False,
        },
        checkpointer=checkpointer,
    )
    return agent, checkpointer
