# 数据契约与审计对象

_MedAudit-Agent 的核心数据模型说明。_

---

## 📋 关键对象

| 对象 | 说明 | 位置 |
| --- | --- | --- |
| `AuditRequest` | 单次审核请求，包含案件 ID、文档类型和多 OCR 来源 | `backend/app/domain/schemas.py` |
| `OcrSource` | OCR 或视觉模型原始输出 | `backend/app/domain/schemas.py` |
| `StructuredClaim` | 统一结构化理赔/票据对象 | `backend/app/domain/schemas.py` |
| `ConsistencyFinding` | 多源 OCR 或字段一致性判断 | `backend/app/domain/schemas.py` |
| `AuditIssue` | 规则或 Agent 命中的异常项 | `backend/app/domain/schemas.py` |
| `Evidence` | 字段级证据链 | `backend/app/domain/schemas.py` |
| `AuditEvent` | 审计事件和工作流日志 | `backend/app/domain/events.py` |

## 📋 证据链原则

- 每个高风险结论必须能回溯到原始 OCR 文本、字段路径和规则 ID。
- 报告生成只能引用结构化字段、规则命中结果和证据对象。
- 人工复核结果应作为新的 `AuditEvent` 写入案件时间线。
- 模型版本、规则版本和提示词版本应在生产环境中纳入审计日志。
