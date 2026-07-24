# M07 · Approval Gate Agent

演示 **Human-in-the-Loop**：对危险工具（删除、对外通知）设置 `interrupt_on`，  
配合 `MemorySaver` checkpointer，在同一 `thread_id` 上 `approve / reject` 后继续。

## 运行

```powershell
cd modules\M07-approval-gate
python -m src.main --demo
```

CLI 会打印待审批动作，并提示你输入 `a`(批准) / `r`(拒绝)。

详见 [解释文档.md](./解释文档.md)。
