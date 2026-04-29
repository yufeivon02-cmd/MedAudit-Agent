# MedAudit-Agent API 摘要

_面向评审和后续开发的接口说明。_

---

## 📋 接口概览

| 方法 | 路径 | 用途 |
| --- | --- | --- |
| `GET` | `/health` | 服务健康检查 |
| `POST` | `/api/v1/audit` | 提交 OCR/视觉模型结果并生成审核报告 |

## 📋 核心请求

```json
{
  "case_id": "demo-claim-001",
  "document_type": "outpatient_invoice",
  "ocr_sources": [
    {
      "provider": "paddleocr",
      "confidence": 0.91,
      "text": "医院：脱敏眼科医院\n合计：236.00\n个人总负担：3,261.91"
    },
    {
      "provider": "mimo_vision",
      "confidence": 0.88,
      "text": "医疗机构名称：脱敏眼科医院\n金额合计：236.00\n个人总负担：3,251.91"
    }
  ],
  "policy_context": "商业医疗险门诊理赔初审。关键金额字段冲突应进入人工复核。"
}
```

## 📋 核心响应

```json
{
  "case_id": "demo-claim-001",
  "risk_level": "high",
  "structured_claim": {
    "document_type": "outpatient_invoice",
    "hospital_name": "脱敏眼科医院",
    "total_amount": {
      "value": 236.0,
      "currency": "CNY"
    }
  },
  "consistency_findings": [],
  "issues": [],
  "report_markdown": "# MedAudit-Agent 审核报告",
  "metrics": {
    "agent_steps": 6,
    "mimo_ready": true
  }
}
```
