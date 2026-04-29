import logging
import random

from src.dlq import dlq
from src.event_model import Event
from src.metrics import metrics
from src.retry_policy import retry_with_backoff

logger = logging.getLogger("event-processor")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

processed_event_ids: set[str] = set()


class EventProcessor:
    def process(self, event: Event) -> dict:
        if event.event_id in processed_event_ids:
            metrics.duplicates += 1
            logger.info("duplicate_event_skipped event_id=%s", event.event_id)
            return {"status": "duplicate_skipped", "event_id": event.event_id}

        try:
            result = retry_with_backoff(lambda: self._handle_event(event))
            processed_event_ids.add(event.event_id)
            metrics.processed += 1
            return result
        except Exception as exc:
            metrics.failed += 1
            metrics.dead_lettered += 1
            dlq.publish(event, reason=str(exc))
            logger.error("event_dead_lettered event_id=%s reason=%s", event.event_id, exc)
            return {"status": "dead_lettered", "event_id": event.event_id, "reason": str(exc)}

    def _handle_event(self, event: Event) -> dict:
        if event.event_type == "simulate.failure":
            raise ValueError("forced failure for DLQ demonstration")

        if event.payload.get("simulate_transient_error") and random.random() < 0.5:
            raise TimeoutError("temporary downstream timeout")

        logger.info("event_processed event_id=%s type=%s", event.event_id, event.event_type)
        return {"status": "processed", "event_id": event.event_id}


processor = EventProcessor()
