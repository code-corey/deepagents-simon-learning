"""M01：浅层 Agent 与 Deep Agent 能力对照实验（无需 API）。"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass
class GapItem:
    """手段-目的差距项。"""

    goal_gap: str
    shallow_enough: bool
    deep_operator: str
    rationale: str


@dataclass
class SimulationReport:
    """一次场景模拟的完整报告。"""

    scenario: str
    shallow_failures: list[str]
    unlocked_capabilities: list[str]
    score_shallow: int
    score_deep: int
    gaps: list[GapItem] = field(default_factory=list)
    narrative: list[str] = field(default_factory=list)


class ShallowAgentSimulator:
    """模拟只有「工具循环 + 消息堆积」的浅层 Agent。

    该类不调用真实模型，而是按固定规则展示长任务失败模式。
    """

    def run(self, scenario: str) -> tuple[list[str], int, list[str]]:
        """运行浅层模拟。

        Args:
            scenario: 场景名称，如 research / refactor / ops。

        Returns:
            (失败列表, 分数0-100, 叙事步骤)。
        """
        failures: list[str] = []
        narrative: list[str] = [
            "接收用户目标",
            "直接调用工具，未形成显式待办",
            "把工具原始输出完整追加到 messages",
        ]
        if scenario == "research":
            failures = [
                "无 write_todos：遗漏「交叉验证」步骤",
                "上下文膨胀：3 次搜索原文全部进入对话",
                "角色混杂：同一 Agent 边搜边写，结构混乱",
                "中间稿只存在于对话，无法按文件复用",
            ]
            narrative.append("试图一次性写出长文 → 结构漂移")
        elif scenario == "refactor":
            failures = [
                "无文件系统沙箱边界：误改范围不可控",
                "无子代理隔离：分析与修改互相污染上下文",
                "无 HITL：危险写操作直接执行",
            ]
            narrative.append("连续 edit 多个文件 → 难以回滚叙事")
        else:
            failures = [
                "无审批门禁：删除/发信等动作不可人工拦截",
                "无持久 thread：中断后无法按同一 thread_id 恢复",
            ]
            narrative.append("工具连发 → 出错后状态不可恢复")
        score = max(10, 55 - 10 * len(failures))
        return failures, score, narrative


class DeepCapabilityChecklist:
    """按 Deep Agent 能力清单逐步「解锁」并评估。

    每个能力对应缩小一类目标差距的算子。
    """

    CAPABILITIES: list[tuple[str, str]] = [
        ("planning", "启用 write_todos：把目标拆成可跟踪步骤"),
        ("filesystem", "启用文件系统：大结果落地，按需读取"),
        ("subagents", "启用 subagents：隔离调研/写作等角色"),
        ("memory_skills", "启用 memory/skills：稳定规范与按需技能"),
        ("hitl", "启用 interrupt_on + checkpointer：危险动作可审批"),
    ]

    def run(self, scenario: str) -> tuple[list[str], int, list[str], list[GapItem]]:
        """运行 Deep 能力解锁模拟。

        Args:
            scenario: 场景名称。

        Returns:
            (已解锁能力说明, 分数, 叙事, 差距表)。
        """
        unlocked = [f"{name}: {desc}" for name, desc in self.CAPABILITIES]
        narrative = [
            "主 Agent 作为协调者接收目标",
            "先 write_todos 形成计划",
            "搜索结果写入文件，而不是塞满 messages",
            "task 委派 researcher / writer 子代理，只回收摘要",
            "必要时 interrupt 等待人类 approve/reject",
        ]
        gaps = self._gaps_for(scenario)
        score = 88 if scenario == "research" else 90
        return unlocked, score, narrative, gaps

    def _gaps_for(self, scenario: str) -> list[GapItem]:
        """构造场景对应的手段-目的差距表。

        Args:
            scenario: 场景名称。

        Returns:
            差距项列表。
        """
        common = [
            GapItem(
                goal_gap="多步骤不遗漏",
                shallow_enough=False,
                deep_operator="write_todos",
                rationale="待办进入 agent state，可跟踪 pending/in_progress/completed",
            ),
            GapItem(
                goal_gap="长输出不撑爆上下文",
                shallow_enough=False,
                deep_operator="filesystem backend",
                rationale="大结果落盘，模型用 read_file/grep 按需取用",
            ),
            GapItem(
                goal_gap="角色专注、可并行",
                shallow_enough=False,
                deep_operator="subagents + task",
                rationale="子代理隔离上下文，只回传精炼摘要",
            ),
        ]
        if scenario == "ops":
            common.append(
                GapItem(
                    goal_gap="危险动作可控",
                    shallow_enough=False,
                    deep_operator="interrupt_on + checkpointer",
                    rationale="同一 thread_id 上暂停与 resume(approve/reject)",
                )
            )
        else:
            common.append(
                GapItem(
                    goal_gap="规范可复用",
                    shallow_enough=False,
                    deep_operator="memory + skills",
                    rationale="memory 常驻偏好；skills 按需渐进披露",
                )
            )
        return common


def simulate(scenario: str) -> SimulationReport:
    """执行完整对照实验。

    Args:
        scenario: research / refactor / ops。

    Returns:
        结构化对照报告。
    """
    shallow = ShallowAgentSimulator()
    deep = DeepCapabilityChecklist()
    s_fail, s_score, s_narr = shallow.run(scenario)
    d_unlock, d_score, d_narr, gaps = deep.run(scenario)
    return SimulationReport(
        scenario=scenario,
        shallow_failures=s_fail,
        unlocked_capabilities=d_unlock,
        score_shallow=s_score,
        score_deep=d_score,
        gaps=gaps,
        narrative=[f"[浅层] {x}" for x in s_narr] + [f"[Deep] {x}" for x in d_narr],
    )


def render_text(report: SimulationReport) -> str:
    """把报告渲染为终端可读文本。

    Args:
        report: 模拟报告。

    Returns:
        多行字符串。
    """
    lines = [
        f"=== M01 Capability Lab · 场景: {report.scenario} ===",
        "",
        f"浅层得分: {report.score_shallow}/100",
        f"Deep 得分: {report.score_deep}/100",
        "",
        "【浅层失败模式】",
        *[f"- {x}" for x in report.shallow_failures],
        "",
        "【Deep 能力解锁】",
        *[f"- {x}" for x in report.unlocked_capabilities],
        "",
        "【手段-目的差距表】",
    ]
    for gap in report.gaps:
        lines.append(
            f"- 差距: {gap.goal_gap} | 浅层够用? {gap.shallow_enough} | "
            f"算子: {gap.deep_operator} | 理由: {gap.rationale}"
        )
    lines.extend(["", "【叙事时间线】", *[f"- {x}" for x in report.narrative]])
    lines.append("")
    lines.append("下一步: 阅读 解释文档.md，然后进入 M02 跑通 create_deep_agent。")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    """命令行入口。

    Args:
        argv: 可选参数列表。

    Returns:
        进程退出码。
    """
    parser = argparse.ArgumentParser(description="M01 Deep Agents 能力对照实验")
    parser.add_argument(
        "--scenario",
        choices=["research", "refactor", "ops"],
        default="research",
        help="选择模拟场景",
    )
    parser.add_argument("--json", action="store_true", help="以 JSON 输出")
    args = parser.parse_args(argv)
    report = simulate(args.scenario)
    if args.json:
        payload: dict[str, Any] = asdict(report)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(render_text(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
