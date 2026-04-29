from app.agents.base import Agent
from app.domain.schemas import AuditIssue, ConsistencyFinding, RiskLevel


class EvidenceTraceAgent(Agent[tuple[list[AuditIssue], list[ConsistencyFinding]], dict]):
    name = "evidence-trace"

    def run(self, payload: tuple[list[AuditIssue], list[ConsistencyFinding]]) -> dict:
        issues, findings = payload
        high_risk = [issue for issue in issues if issue.risk_level in {RiskLevel.HIGH, RiskLevel.CRITICAL}]
        return {
            "issue_count": len(issues),
            "high_risk_count": len(high_risk),
            "finding_count": len(findings),
            "trace_quality": "field-level" if issues else "summary-level",
            "human_review_required": bool(high_risk),
        }
