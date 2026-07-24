# M04 · Workspace File Agent

面向「杂乱收件箱整理」的小项目：结合 **自定义工具 + FilesystemBackend**，让 Agent 在沙箱目录里读文件、分类、生成索引。

## 运行

```powershell
cd modules\M04-workspace-file-agent
python -m src.seed   # 生成示例 inbox 文件
python -m src.main
```

Agent 会在 `sandbox/` 下工作，整理结果写入 `sandbox/outbox/index.md`。

详见 [解释文档.md](./解释文档.md)。
