# M05 · Research Writer Pipeline

主 Agent + 两个子代理：`researcher`（搜集要点）与 `writer`（写短文）。  
演示 Deep Agents 的 **委派与上下文隔离**：子代理只回传摘要，避免主上下文膨胀。

## 运行

```powershell
cd modules\M05-research-writer
python -m src.main --topic "Deep Agents 的子代理机制"
```

输出写入 `workspace/article.md`。

详见 [解释文档.md](./解释文档.md)。
