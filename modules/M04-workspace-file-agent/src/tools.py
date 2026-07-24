"""文档分类工具。"""

from __future__ import annotations

from langchain.tools import tool

_RULES: list[tuple[str, list[str]]] = [
    ("发票报销", ["发票", "报销", "金额", "税率"]),
    ("会议纪要", ["会议", "纪要", "议题", "决议"]),
    ("技术方案", ["架构", "方案", "API", "部署"]),
    ("其它", []),
]


@tool
def classify_document(text: str) -> str:
    """根据关键词对文档做粗分类。

    Args:
        text: 文档文本或摘要。

    Returns:
        分类名称与匹配到的关键词说明。
    """
    lowered = text.lower()
    for label, keywords in _RULES:
        if not keywords:
            continue
        hits = [k for k in keywords if k.lower() in lowered or k in text]
        if hits:
            return f"分类={label}; 命中关键词={','.join(hits)}"
    return "分类=其它; 命中关键词=无"
