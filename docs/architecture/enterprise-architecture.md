# MedAudit-Agent 企业级架构说明

## 架构目标

MedAudit-Agent 的目标是把“医疗票据 OCR”升级为“可解释的审核 Agent”。系统通过 MiMo 完成长上下文理解、语义归一和报告生成，通过规则引擎完成金额、字段和合规性兜底校验，最终输出可审计、可复核、可扩展的审核结论。

## 分层架构

```mermaid
flowchart TD
  A[材料输入层<br/>图片/PDF/OCR/JSON] --> B[多模态识别与 OCR 聚合层]
  B --> C[结构化抽取层<br/>Claim JSON + Evidence]
  C --> D[规则与知识库层<br/>金额/字段/理赔规则]
  D --> E[MiMo Agent 推理层<br/>对比/解释/报告]
  E --> F[审核工作台<br/>风险队列/报告/人工反馈]
  F --> G[评估闭环<br/>准确率/召回率/漏判率]
  G --> C
```

## 后端模块

- `app.api.audit`：审核 API 入口，负责接收统一请求。
- `app.domain.schemas`：企业级数据契约，保证 Agent、规则和前端共享同一语义。
- `app.agents.*`：六个 Agent 的职责边界。
- `app.rules.rule_engine`：确定性规则校验，避免完全依赖模型自由推理。
- `app.services.audit_orchestrator`：编排完整审核链路。
- `app.core.mimo_client`：MiMo API 边界，便于从 Mock 切换到真实模型。

## 企业能力扩展

- 批量审核：引入消息队列，按案件分片并行处理。
- 审计日志：记录每个 Agent 输入、输出、模型版本和规则版本。
- 权限隔离：审核员、复核员、管理员三类角色。
- 隐私保护：脱敏存储，敏感字段加密，报告导出水印。
- 评估体系：字段抽取准确率、异常检测召回率、漏判率、人工节省时间。

## 为什么适合 MiMo 高额度 Token

单个案件包含多页材料、多 OCR 备选结果和多轮 Agent 推理。为了降低漏判，系统需要让 MiMo 多次处理长上下文：先结构化，再对比，再解释，再报告。批量评估 Prompt、规则和 Agent 架构时，Token 消耗会自然放大，且每一次调用都服务于明确的行业场景。
