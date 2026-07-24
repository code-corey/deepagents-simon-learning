# Deep Agents 西蒙学习法 · 知识仓库

用 **Herbert Simon（西蒙）学习法** 把 [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview) 拆成 **7 个层层递进的完整小项目**。

每个模块都包含：

- 可独立运行的 Python 小项目
- 一篇《解释文档.md》（概念 → 原理 → 手段-目的 → 实践路径 → 自测）
- `README.md`（怎么跑）

资料来源以 Context7 / 官方文档为准：`/websites/langchain_oss_python_deepagents`、`/langchain-ai/deepagents`。

## 学习路线（西蒙法）

| 模块 | 小项目 | 你要搞清楚的问题 |
|------|--------|------------------|
| M01 | Agent Capability Lab | 浅层 Agent 缺什么？Deep Agent 补了什么？ |
| M02 | Hello Deep Agent | 如何用 `create_deep_agent` 跑通最小闭环？ |
| M03 | Trip Planner | `write_todos` 如何支撑多步规划？ |
| M04 | Workspace File Agent | Tools + FilesystemBackend 如何管上下文？ |
| M05 | Research Writer | Subagents 如何隔离上下文并委派？ |
| M06 | Knowledge Assistant | Memory / Skills 如何做渐进披露？ |
| M07 | Approval Gate | HITL + Checkpointer 如何进入可生产形态？ |

详细地图见 [LEARNING_MAP.md](./LEARNING_MAP.md)。

## 快速开始

```powershell
cd E:\MyGithub\deepagents-simon-learning
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
# 编辑 .env，填入 OPENAI_API_KEY（或其它 Provider）与 DEEPAGENTS_MODEL
```

然后进入任意模块：

```powershell
cd modules\M02-hello-deep-agent
python -m src.main
```

> M01 **不需要** API Key，可先跑通认知地图。

## 目录结构

```text
deepagents-simon-learning/
├── LEARNING_MAP.md
├── requirements.txt
├── shared/                 # 跨模块工具
└── modules/
    ├── M01-agent-capability-lab/
    ├── M02-hello-deep-agent/
    ├── M03-trip-planner/
    ├── M04-workspace-file-agent/
    ├── M05-research-writer/
    ├── M06-knowledge-assistant/
    └── M07-approval-gate/
```

## 建议学习节奏

1. 先读模块《解释文档.md》的 L1（能说清）
2. 跑通项目，对照 L2（能改配置）
3. 完成文末「自测题 / 挑战任务」达到 L3（能独立搭场景）

## License

MIT
