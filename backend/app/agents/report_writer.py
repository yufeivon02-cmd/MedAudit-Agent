from app.agents.base import Agent
from app.domain.schemas import AuditIssue, ConsistencyFinding, RiskLevel, StructuredClaim


class ReportWriterAgent(Agent[tuple[StructuredClaim, list[ConsistencyFinding], list[AuditIssue], RiskLevel], str]):
    name = "report-writer"

    def run(self, payload: tuple[StructuredClaim, list[ConsistencyFinding], list[AuditIssue], RiskLevel]) -> str:
        claim, findings, issues, risk_level = payload
        issue_lines = "\n".join(
            f"- [{issue.risk_level}] {issue.title}: {issue.description} 建议：{issue.suggestion}"
            for issue in issues
        ) or "- 未发现高风险异常。"
        finding_lines = "\n".join(
            f"- {finding.field}: {finding.verdict}。{finding.reason}"
            for finding in findings
        ) or "- 当前样本未形成可展示的一致性对比。"

        return f"""# MedAudit-Agent 审核报告

## 审核摘要

- 风险等级：{risk_level}
- 医疗机构：{claim.hospital_name or "未识别"}
- 患者：{claim.patient_name_masked or "未识别"}
- 票据号码：{claim.invoice_no or "未识别"}
- 就诊日期：{claim.visit_date or "未识别"}
- 总金额：{claim.total_amount.value if claim.total_amount else "未识别"}

## 一致性检查

{finding_lines}

## 异常项与复核建议

{issue_lines}

## 审核结论

系统已完成 OCR 清洗、结构化抽取、规则审计和证据链整理。中高风险样本应进入人工复核队列；低风险样本可作为自动初审通过候选。
"""
