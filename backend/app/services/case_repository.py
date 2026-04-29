from app.domain.schemas import AuditRequest, AuditResponse


class CaseRepository:
    """Persistence boundary for audit cases.

    The prototype keeps this as an interface-shaped in-memory store so the
    architecture reads like an enterprise service without binding the demo to a
    database. Production deployments can replace it with PostgreSQL or MongoDB.
    """

    def __init__(self) -> None:
        self._requests: dict[str, AuditRequest] = {}
        self._responses: dict[str, AuditResponse] = {}

    def save_request(self, request: AuditRequest) -> None:
        self._requests[request.case_id] = request

    def save_response(self, response: AuditResponse) -> None:
        self._responses[response.case_id] = response

    def get_response(self, case_id: str) -> AuditResponse | None:
        return self._responses.get(case_id)
