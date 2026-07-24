"""创建调研写作流水线 Agent（含 subagents）。"""

from __future__ import annotations

from deepagents import create_deep_agent

from src.tools import extract_bullets, format_article, lookup_topic

RESEARCHER = {
    "name": "researcher",
    "description": "当需要搜集资料、提取要点时使用。只返回精炼要点，不返回长原文。",
    "system_prompt": (
        "你是研究员。使用 lookup_topic 与 extract_bullets。"
        "IMPORTANT: 只返回不超过 8 条要点摘要，不要贴原始长文。"
    ),
    "tools": [lookup_topic, extract_bullets],
}

WRITER = {
    "name": "writer",
    "description": "当需要把要点组织成中文短文时使用。",
    "system_prompt": (
        "你是技术写作者。使用 format_article 生成结构清晰的中文短文。"
        "不要编造研究者未提供的事实。"
    ),
    "tools": [format_article],
}

SYSTEM_PROMPT = """你是调研写作主编（协调者）。
流程：
1. write_todos 规划
2. 用 task 委派 researcher 获取要点
3. 用 task 委派 writer 生成文章
4. 汇总并写入 workspace/article.md
约束：自己不要直接做深度调研；把脏活交给子代理；对用户给出最终文章与文件路径。
"""


def create_pipeline_agent(model: str):
    """构建主从流水线 Agent。

    Args:
        model: 模型标识。

    Returns:
        Deep Agent 实例。
    """
    return create_deep_agent(
        model=model,
        system_prompt=SYSTEM_PROMPT,
        subagents=[RESEARCHER, WRITER],
    )
