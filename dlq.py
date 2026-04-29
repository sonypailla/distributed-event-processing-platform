from src.event_model import Event


class DeadLetterQueue:
    """In-memory DLQ for demo purposes. Replace with Kafka topic/SQS in production."""

    def __init__(self) -> None:
        self._events: list[dict] = []

    def publish(self, event: Event, reason: str) -> None:
        self._events.append({"event": event.model_dump(), "reason": reason})

    def list_events(self) -> list[dict]:
        return self._events


dlq = DeadLetterQueue()
