from fastapi import FastAPI

from src.dlq import dlq
from src.event_model import Event
from src.metrics import metrics
from src.processor import processor

app = FastAPI(title="Distributed Event Processing Platform")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/events")
def ingest_event(event: Event) -> dict:
    return processor.process(event)


@app.get("/metrics")
def get_metrics() -> dict:
    return metrics.snapshot()


@app.get("/dlq")
def get_dlq() -> list[dict]:
    return dlq.list_events()
