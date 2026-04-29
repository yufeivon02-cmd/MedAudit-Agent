from app.domain.schemas import AuditRequest, DocumentType, OcrSource
from app.services.audit_orchestrator import AuditOrchestrator


def test_audit_flags_amount_mismatch():
    request = AuditRequest(
        case_id="demo-001",
        document_type=DocumentType.OUTPATIENT_INVOICE,
        ocr_sources=[
            OcrSource(
                provider="paddleocr",
                text="""
                医院：脱敏眼科医院
                姓名：张三
                发票号：INV20260430001
                就诊日期：2026-04-30
                合计：236.00
                眼压检查 8.00
                泪膜破裂时间测定 15.00
                """,
                confidence=0.91,
            )
        ],
    )

    response = AuditOrchestrator().run(request)

    assert response.risk_level == "high"
    assert any(issue.rule_id == "amount_sum_check" for issue in response.issues)
