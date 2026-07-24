"""创建旅行规划 Deep Agent。"""

from __future__ import annotations

from deepagents import create_deep_agent

from src.tools import estimate_budget, estimate_transport, list_attractions

SYSTEM_PROMPT = """你是专业旅行规划 Agent（教学项目）。
必须遵守：
1. 开始执行前，先使用内置 write_todos 写出清晰步骤（收集景点、交通、预算、编排行程、自检）。
2. 逐步把 todos 标为 in_progress / completed。
3. 优先调用提供的工具获取数据，不要编造具体票价。
4. 最终用中文输出「日程表 + 预算摘要 + 注意事项」。
5. 若可以，把完整行程写入工作区文件 itinerary.md。
"""


def create_trip_agent(model: str):
    """构建旅行规划 Agent。

    Args:
        model: 模型标识。

    Returns:
        Deep Agent 实例。
    """
    return create_deep_agent(
        model=model,
        tools=[list_attractions, estimate_transport, estimate_budget],
        system_prompt=SYSTEM_PROMPT,
    )
