"""旅行规划领域工具（本地假数据，避免强依赖外部搜索 API）。"""

from __future__ import annotations

from langchain.tools import tool

_CITY_DATA: dict[str, dict[str, object]] = {
    "成都": {
        "attractions": ["宽窄巷子", "大熊猫繁育研究基地", "锦里", "武侯祠", "都江堰"],
        "food": ["火锅", "串串", "担担面"],
        "transport_per_day": 80,
        "ticket_avg": 60,
        "meal_avg": 120,
    },
    "杭州": {
        "attractions": ["西湖", "灵隐寺", "宋城", "河坊街", "龙井村"],
        "food": ["西湖醋鱼", "龙井虾仁", "片儿川"],
        "transport_per_day": 70,
        "ticket_avg": 50,
        "meal_avg": 110,
    },
    "上海": {
        "attractions": ["外滩", "豫园", "迪士尼", "武康路", "博物馆"],
        "food": ["生煎", "小笼包", "本帮菜"],
        "transport_per_day": 90,
        "ticket_avg": 120,
        "meal_avg": 140,
    },
}


def _city_or_default(city: str) -> dict[str, object]:
    """查找城市数据，未知城市返回通用模板。

    Args:
        city: 城市名。

    Returns:
        城市数据字典。
    """
    return _CITY_DATA.get(
        city,
        {
            "attractions": [f"{city}博物馆", f"{city}老街", f"{city}公园"],
            "food": ["本地特色小吃", "家常菜"],
            "transport_per_day": 80,
            "ticket_avg": 50,
            "meal_avg": 100,
        },
    )


@tool
def list_attractions(city: str, limit: int = 5) -> str:
    """列出城市热门景点与美食线索。

    Args:
        city: 城市名称。
        limit: 返回景点数量上限。

    Returns:
        可读的景点与美食摘要。
    """
    data = _city_or_default(city)
    attractions = list(data["attractions"])[: max(1, limit)]
    food = list(data["food"])
    return (
        f"城市: {city}\n"
        f"景点: {', '.join(attractions)}\n"
        f"美食: {', '.join(food)}"
    )


@tool
def estimate_transport(city: str, days: int) -> str:
    """估算市内交通费用。

    Args:
        city: 城市名称。
        days: 出行天数。

    Returns:
        交通费用估算文本。
    """
    data = _city_or_default(city)
    per_day = int(data["transport_per_day"])
    total = per_day * max(1, days)
    return f"{city} {days} 日市内交通估算约 ¥{total}（按 ¥{per_day}/天）"


@tool
def estimate_budget(city: str, days: int, people: int = 1) -> str:
    """估算门票+餐饮+交通的粗预算。

    Args:
        city: 城市名称。
        days: 出行天数。
        people: 出行人数。

    Returns:
        预算估算文本。
    """
    data = _city_or_default(city)
    days = max(1, days)
    people = max(1, people)
    transport = int(data["transport_per_day"]) * days
    tickets = int(data["ticket_avg"]) * days
    meals = int(data["meal_avg"]) * days
    per_person = transport + tickets + meals
    total = per_person * people
    return (
        f"{city} {days} 日 {people} 人粗预算约 ¥{total} "
        f"(人均 ¥{per_person} = 交通{transport}+门票{tickets}+餐饮{meals})"
    )
