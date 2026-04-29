from app.agents.consistency_checker import ConsistencyCheckerAgent
from app.agents.evidence_trace import EvidenceTraceAgent
from app.agents.ocr_cleaner import OcrCleanerAgent
from app.agents.report_writer import ReportWriterAgent
from app.agents.structure_extractor import StructureExtractorAgent
from app.domain.events import AuditEvent, AuditEventType
from app.domain.schemas import AuditRequest, AuditResponse, RiskLevel
from app.rules.rule_engine import RuleEngine
from app.services.audit_event_bus import AuditEventBus
from app.services.case_repository import CaseRepository


class AuditOrchestrator:
    def __init__(self) -> None:
        self.cleaner = OcrCleanerAgent()
        self.extractor = StructureExtractorAgent()
        self.checker = ConsistencyCheckerAgent()
        self.rules = RuleEngine()
        self.evidence = EvidenceTraceAgent()
        self.reporter = ReportWriterAgent()
        self.repository = CaseRepository()
        self.events = AuditEventBus()

    def run(self, request: AuditRequest) -> AuditResponse:
        self.repository.save_request(request)
        self._publish(request.case_id, AuditEventType.CASE_CREATED, {"ocr_source_count": len(request.ocr_sources)})
        cleaned_text, evidence, warnings = self.cleaner.run(request.ocr_sources)
        self._publish(request.case_id, AuditEventType.OCR_NORMALIZED, {"warning_count": len(warnings)})
        claim = self.extractor.run((cleaned_text, evidence, warnings, request.document_type))
        self._publish(request.case_id, AuditEventType.STRUCTURE_EXTRACTED, {"item_count": len(claim.items)})
        findings = self.checker.run((claim, request.ocr_sources))
        issues = self.rules.evaluate(claim)
        self._publish(request.case_id, AuditEventType.RULES_EVALUATED, {"issue_count": len(issues)})
        risk_level = self._resolve_risk(issues, findings)
        trace_metrics = self.evidence.run((issues, findings))
        report = self.reporter.run((claim, findings, issues, risk_level))
        response = AuditResponse(
            case_id=request.case_id,
            structured_claim=claim,
            consistency_findings=findings,
            issues=issues,
            risk_level=risk_level,
            report_markdown=report,
            metrics={
                "agent_steps": 6,
                "mimo_ready": True,
                "evidence_trace": trace_metrics,
                "estimated_token_use_per_case": "18k-120k depending on pages and OCR alternatives",
            },
        )
        self.repository.save_response(response)
        self._publish(request.case_id, AuditEventType.REPORT_GENERATED, {"risk_level": risk_level})
        if trace_metrics["human_review_required"]:
            self._publish(request.case_id, AuditEventType.HUMAN_REVIEW_REQUESTED, trace_metrics)
        return response

    @staticmethod
    def _resolve_risk(issues, findings) -> RiskLevel:
        levels = [issue.risk_level for issue in issues] + [finding.risk_level for finding in findings]
        if RiskLevel.CRITICAL in levels:
            return RiskLevel.CRITICAL
        if RiskLevel.HIGH in levels:
            return RiskLevel.HIGH
        if RiskLevel.MEDIUM in levels:
            return RiskLevel.MEDIUM
        return RiskLevel.LOW

    def _publish(self, case_id: str, event_type: AuditEventType, payload: dict) -> None:
        event = AuditEvent(
            event_id=f"{case_id}:{event_type}:{len(self.events.events) + 1}",
            case_id=case_id,
            event_type=event_type,
            payload=payload,
        )
        self.events.publish(event)
