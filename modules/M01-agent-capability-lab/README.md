# M01 · Agent Capability Lab

对比「浅层 Tool-Calling Agent」与「Deep Agent 能力清单」，**无需 API Key**。

## 运行

```powershell
cd modules\M01-agent-capability-lab
python -m src.main
python -m src.main --scenario research
python -m src.main --json
```

## 你会看到

1. 浅层 Agent 在长任务上的失败模式（上下文膨胀、无规划、无委派）
2. Deep Agent 四层能力如何逐项「补洞」
3. 一份手段-目的差距表（西蒙法核心练习）

详细讲解见 [解释文档.md](./解释文档.md)。
