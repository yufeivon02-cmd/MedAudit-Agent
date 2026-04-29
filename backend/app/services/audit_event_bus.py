from app.domain.events import AuditEvent


class AuditEventBus:
    """Event boundary for observability and future workflow automation."""

    def __init__(self) -> None:
        self.events: list[AuditEvent] = []

    def publish(self, event: AuditEvent) -> None:
        self.events.append(event)

    def list_case_events(self, case_id: str) -> list[AuditEvent]:
        return [event for event in self.events if event.case_id == case_id]
