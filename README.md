# Distributed Event Processing Platform

Fault-tolerant event-driven processing service built with Python, Kafka-style message flow, retry queues, dead-letter queues, and recovery mechanisms.

This project demonstrates production platform engineering concepts used in high-throughput systems: event ingestion, idempotent processing, retries, failure isolation, DLQs, observability hooks, and graceful shutdown.

## Why this project matters

Modern distributed systems fail in many ways: network timeouts, malformed events, temporary downstream errors, duplicate messages, and partial processing. This project shows how to design an event-processing service with a failure-first mindset.

## Key Features

- Event-driven architecture
- Retry handling with exponential backoff
- Dead-letter queue for failed events
- Idempotency checks to avoid duplicate processing
- Structured JSON logging
- Metrics endpoint for processed, failed, retried, and DLQ events
- Docker-ready setup
- Clean modular code for recruiters and hiring managers to review quickly

## Tech Stack

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn
- Docker
- Kafka-style event architecture

## Project Structure

```text
distributed-event-processing-platform/
├── src/
│   ├── main.py
│   ├── event_model.py
│   ├── processor.py
│   ├── retry_policy.py
│   ├── dlq.py
│   └── metrics.py
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

## Run Locally

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn src.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Example Event

POST `/events`

```json
{
  "event_id": "txn-1001",
  "event_type": "payment.created",
  "payload": {
    "amount": 250.75,
    "currency": "USD",
    "customer_id": "cust_123"
  }
}
```

## Metrics

GET `/metrics`

Returns service-level counters:

```json
{
  "processed": 12,
  "failed": 1,
  "retried": 2,
  "dead_lettered": 1,
  "duplicates": 0
}
```

## Resume Alignment

This project maps directly to platform engineering skills:

- Kafka/event-driven systems
- Retry queues and DLQs
- Failure isolation
- Production observability
- Distributed systems design
- Backend service ownership

## Future Improvements

- Add real Kafka producer/consumer using Confluent Kafka
- Persist idempotency keys in Redis/PostgreSQL
- Export metrics to Prometheus
- Add Kubernetes manifests and Terraform infrastructure
