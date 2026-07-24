"""创建 Knowledge Assistant。"""

from __future__ import annotations

from pathlib import Path

from deepagents import create_deep_agent

from src.tools import save_note

SYSTEM_PROMPT = """你是团队知识助手。
1. 遵守 memory 中的项目约定。
2. 按任务选择合适 skill（会议纪要 / 决策记录）。
3. 整理完成后必须调用 save_note 保存。
4. 用中文简要说明你选用了哪个技能以及保存路径。
"""


def create_knowledge_agent(model: str, module_dir: Path):
    """构建带 memory 与 skills 的助手。

    Args:
        model: 模型标识。
        module_dir: 模块根目录。

    Returns:
        Deep Agent 实例。
    """
    memory_file = module_dir / "memory" / "AGENTS.md"
    skills_dir = module_dir / "skills"
    return create_deep_agent(
        model=model,
        tools=[save_note],
        system_prompt=SYSTEM_PROMPT,
        memory=[str(memory_file)],
        skills=[str(skills_dir)],
    )
