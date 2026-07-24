# M06 · Knowledge Assistant

演示 **Memory（常驻） + Skills（按需渐进披露）**：

- `memory/AGENTS.md`：项目约定，始终进入系统上下文
- `skills/meeting-notes`、`skills/decision-log`：按任务需要加载

## 运行

```powershell
cd modules\M06-knowledge-assistant
python -m src.main --once "把今天的站会纪要按技能模板整理：讨论了发布延期"
python -m src.main
```

详见 [解释文档.md](./解释文档.md)。
