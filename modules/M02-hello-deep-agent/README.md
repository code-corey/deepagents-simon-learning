# M02 · Hello Deep Agent

最小可运行 Deep Agent：一条系统提示 + 一个自定义工具 + CLI 对话。

## 运行

```powershell
# 仓库根目录已配置 .env
cd modules\M02-hello-deep-agent
python -m src.main
python -m src.main --once "用中文介绍你自己，并调用 echo_tool 回显 hello"
```

## 关键文件

| 文件 | 作用 |
|------|------|
| `src/agent_factory.py` | `create_deep_agent` 封装 |
| `src/tools.py` | 示例工具 |
| `src/main.py` | CLI 入口 |
| `解释文档.md` | 概念与原理 |

详见 [解释文档.md](./解释文档.md)。
