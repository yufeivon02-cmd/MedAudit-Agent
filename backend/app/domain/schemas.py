from enum import StrEnum
from typing import Any

from pydantic import BaseModel, Field


class RiskLevel(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class DocumentType(StrEnum):
    OUTPATIENT_INVOICE = "outpatient_invoice"
    INPATIENT_DETAIL = "inpatient_detail"
    INSURANCE_CLAIM = "insurance_claim"
    PRESCRIPTION = "prescription"
    MEDICAL_RECORD = "medical_record"
    UNKNOWN = "unknown"


class OcrSource(BaseModel):
    provider: str = Field(..., examples=["paddleocr", "baidu_ocr", "mimo_vision"])
    text: str
    confidence: float | None = Field(default=None, ge=0, le=1)
    raw_payload: dict[str, Any] = Field(default_factory=dict)


class Evidence(BaseModel):
    source: str
    field_path: str
    raw_value: str
    normalized_value: str | None = None
    confidence: float | None = Field(default=None, ge=0, le=1)


class MoneyAmount(BaseModel):
    value: float
    currency: str = "CNY"


class LineItem(BaseModel):
    name: str
    category: str | None = None
    amount: MoneyAmount
    quantity: float | None = None
    evidence: list[Evidence] = Field(default_factory=list)


class StructuredClaim(BaseModel):
    document_type: DocumentType = DocumentType.UNKNOWN
    hospital_name: str | None = None
    patient_name_masked: str | None = None
    invoice_no: str | None = None
    visit_date: str | None = None
    department: str | None = None
    total_amount: MoneyAmount | None = None
    self_paid: MoneyAmount | None = None
    insurance_paid: MoneyAmount | None = None
    items: list[LineItem] = Field(default_factory=list)
    evidence: list[Evidence] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)


class AuditIssue(BaseModel):
    issue_id: str
    rule_id: str
    title: str
    description: str
    risk_level: RiskLevel
    evidence: list[Evidence] = Field(default_factory=list)
    suggestion: str


class ConsistencyFinding(BaseModel):
    field: str
    left: str
    right: str
    verdict: str
    reason: str
    risk_level: RiskLevel = RiskLevel.LOW


class AuditRequest(BaseModel):
    case_id: str
    document_type: DocumentType = DocumentType.UNKNOWN
    ocr_sources: list[OcrSource]
    policy_context: str | None = None


class AuditResponse(BaseModel):
    case_id: str
    structured_claim: StructuredClaim
    consistency_findings: list[ConsistencyFinding]
    issues: list[AuditIssue]
    risk_level: RiskLevel
    report_markdown: str
    metrics: dict[str, Any] = Field(default_factory=dict)
