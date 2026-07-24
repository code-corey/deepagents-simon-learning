# M03 · Trip Planner（规划层）

旅行规划小项目：强调 Deep Agent 内置的 **`write_todos` 多步规划**。  
Agent 会先拆任务，再调用本地「景点/交通/预算」工具，最终输出行程草案。

## 运行

```powershell
cd modules\M03-trip-planner
python -m src.main --city 成都 --days 3
python -m src.main --city 杭州 --days 2 --once "只要美食线，预算中等"
```

产物会写入 `workspace/itinerary.md`（由 Agent 通过文件系统工具生成；若模型未写文件，CLI 也会保存一份摘要）。

详见 [解释文档.md](./解释文档.md)。
