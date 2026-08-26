# 纵向项目：从研究助手到生产 Agent

六个项目不是六个互不相关的 Demo，而是同一条能力链的六个切片。建议复用统一的事件模型、工具注册表、状态存储和评估集。

## 项目清单

| 项目 | 章节 | 新增能力 | 最低验收标准 |
| --- | --- | --- | --- |
| 研究助手 | [57](../chapters/chapter-57/README.md) | 搜索、引用、综合 | 每个关键结论都有来源或“不确定”标记 |
| PDF 分析 | [58](../chapters/chapter-58/README.md) | 文档解析、页码定位 | 能回答跨页问题并返回页码 |
| 邮件 Agent | [59](../chapters/chapter-59/README.md) | 私密数据、草稿与确认 | 默认只读；发送前必须人工确认 |
| 代码 Agent | [60](../chapters/chapter-60/README.md) | 补丁、测试、沙箱 | 修改可回滚，测试失败不自动合并 |
| 个人数字员工 | [61](../chapters/chapter-61/README.md) | 长期任务、多工具 | 每步可取消、可恢复、可审计 |
| 可学习 Agent | [62](../chapters/chapter-62/README.md) | 反馈、记忆更新 | 学习内容可追踪、可删除、可回放 |

## 交付与复盘

- 用 [第 63 章](../chapters/chapter-63/README.md) 做架构对比，不要只比较模型效果。
- 用 [第 64 章](../chapters/chapter-64/README.md) 把 Demo 补成服务：超时、重试、限流、日志、指标、部署和回滚必须有明确策略。
- 用 [第 65 章](../chapters/chapter-65/README.md) 写 README 和演示脚本，展示失败场景与恢复，而不是只展示成功截图。
- 用 [第 66 章](../chapters/chapter-66/README.md) 整理 Issue、测试和贡献者文档。

## 统一事件模型

所有项目建议记录以下事件：`run.started`、`model.requested`、`tool.called`、`tool.completed`、`approval.requested`、`run.failed`、`run.completed`。事件必须带 `run_id`、`step_id`、时间戳、耗时和脱敏后的输入摘要，便于重放和排障。
