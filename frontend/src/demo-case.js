window.MEDAUDIT_DEMO_CASE = {
  caseId: "demo-claim-001",
  title: "脱敏眼科门诊票据审核",
  riskLevel: "High",
  tokenEstimate: "18k-120k",
  agentSteps: [
    "OCR-Cleaner",
    "Structure-Extractor",
    "Consistency-Checker",
    "Rule-Audit",
    "Evidence-Trace",
    "Report-Writer"
  ],
  findings: [
    {
      field: "合计",
      left: "2.394.01",
      right: "2,394.01",
      verdict: "格式等价"
    },
    {
      field: "个人总负担",
      left: "3,261.91",
      right: "3,251.91",
      verdict: "金额冲突"
    },
    {
      field: "检查费",
      left: "236.00",
      right: "明细合计 236.00",
      verdict: "语义一致"
    }
  ]
};
