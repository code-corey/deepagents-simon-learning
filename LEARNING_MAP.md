# 西蒙学习法 · Deep Agents 知识地图

## 方法怎么用在这个仓库里

西蒙（Herbert A. Simon）强调：**有限理性下，把复杂问题切成可处理的块，再逐层加深，并用手段-目的分析把目标落到动作**。

本仓库对每个模块统一采用：

1. **分块（Chunking）**：一次只学一个能力域  
2. **逐层加深（Progressive Deepening）**：L1 概念 → L2 配置 → L3 独立搭场景  
3. **手段-目的（Means-Ends）**：先写清「目标差」，再选工具/子代理/文件系统去缩小差距  
4. **做中学 + 反馈**：每个模块都是完整小项目，跑完再做自测

```mermaid
flowchart TB
  M01[M01 认知地图] --> M02[M02 最小闭环]
  M02 --> M03[M03 规划 write_todos]
  M03 --> M04[M04 工具与文件系统]
  M04 --> M05[M05 子代理委派]
  M05 --> M06[M06 记忆与 Skills]
  M06 --> M07[M07 HITL 与生产化]
```

## Deep Agents 能力总览（官方核心能力映射）

| 能力域 | Deep Agents 机制 | 对应模块 |
|--------|------------------|----------|
| 规划 | `write_todos` | M03 |
| 执行环境 | Tools / Filesystem / Sandbox | M04 |
| 委派 | Subagents + `task` | M05 |
| 上下文 | Memory / Skills / 卸载到文件 | M04 + M06 |
| 人机协同 | `interrupt_on` + Checkpointer | M07 |
| 扩展 | Middleware / Backend / 生产同步 | M07 |

## 每模块三层目标

| 层级 | 含义 | 验收 |
|------|------|------|
| L1 | 能用自己的话解释「为什么需要它」 | 口头复述 + 看解释文档自测前半 |
| L2 | 能改配置并跑通项目 | 换模型 / 改 prompt / 改工具后仍可用 |
| L3 | 能独立搭一个新场景 | 完成挑战任务（写在各模块解释文档末尾） |

## 推荐顺序与跳过策略

- **新手**：严格 M01→M07  
- **已会 LangGraph Agent**：可快读 M01，从 M02 实操  
- **只关心生产落地**：仍建议至少完成 M04 + M05 + M07  

## 参考文档

- Overview: https://docs.langchain.com/oss/python/deepagents/overview  
- Customization: https://docs.langchain.com/oss/python/deepagents/customization  
- Subagents: https://docs.langchain.com/oss/python/deepagents/subagents  
- Context engineering: https://docs.langchain.com/oss/python/deepagents/context-engineering  
- Skills: https://docs.langchain.com/oss/python/deepagents/skills  
- Human-in-the-loop: https://docs.langchain.com/oss/python/deepagents/human-in-the-loop  
- GitHub: https://github.com/langchain-ai/deepagents  
