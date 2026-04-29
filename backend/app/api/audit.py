from fastapi import APIRouter

from app.domain.schemas import AuditRequest, AuditResponse
from app.services.audit_orchestrator import AuditOrchestrator


router = APIRouter(tags=["audit"])
orchestrator = AuditOrchestrator()


@router.post("/audit", response_model=AuditResponse)
def audit_claim(payload: AuditRequest) -> AuditResponse:
    return orchestrator.run(payload)
