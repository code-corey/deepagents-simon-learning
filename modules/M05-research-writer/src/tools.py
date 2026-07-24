"""调研与写作相关工具（本地知识卡，避免强依赖外网搜索）。"""

from __future__ import annotations

from langchain.tools import tool

_KNOWLEDGE = {
    "deep agents": (
        "Deep Agents 是面向复杂多步任务的 Agent Harness。"
        "核心能力包括 write_todos 规划、文件系统上下文、subagents 委派、"
        "memory/skills 与 human-in-the-loop。"
    ),
    "subagent": (
        "子代理在隔离上下文中执行，通过 task 工具启动。"
        "最佳实践是只把精炼摘要返回主 Agent，避免上下文膨胀。"
    ),
    "write_todos": (
        "write_todos 把任务拆成可跟踪状态："
        "pending / in_progress / completed，适合长流程。"
    ),
}


@tool
def lookup_topic(topic: str) -> str:
    """按主题查找本地知识卡。

    Args:
        topic: 主题关键词。

    Returns:
        匹配到的知识文本；若无匹配则返回通用说明。
    """
    key = topic.lower().strip()
    for name, content in _KNOWLEDGE.items():
        if name in key or any(part in key for part in name.split()):
            return f"主题命中[{name}]: {content}"
    return (
        f"未命中专用知识卡。通用要点：先定义目标差距，再选择规划/文件/子代理等算子。"
        f"用户主题={topic}"
    )


@tool
def extract_bullets(text: str, max_items: int = 5) -> str:
    """把长文本压缩成要点列表。

    Args:
        text: 原始文本。
        max_items: 最大要点数。

    Returns:
        Markdown 要点列表。
    """
    parts = [p.strip() for p in text.replace("。", "。\n").split("\n") if p.strip()]
    bullets = parts[: max(1, max_items)]
    return "\n".join(f"- {b}" for b in bullets)


@tool
def format_article(title: str, bullets: str, conclusion: str) -> str:
    """把标题、要点、结论格式化为短文 Markdown。

    Args:
        title: 文章标题。
        bullets: 要点文本。
        conclusion: 结论。

    Returns:
        Markdown 文章。
    """
    return (
        f"# {title}\n\n"
        f"## 要点\n{bullets}\n\n"
        f"## 结论\n{conclusion}\n"
    )
