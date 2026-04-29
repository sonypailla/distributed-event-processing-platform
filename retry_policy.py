import time
from typing import Callable, TypeVar

from src.metrics import metrics

T = TypeVar("T")


def retry_with_backoff(operation: Callable[[], T], max_attempts: int = 3, base_delay: float = 0.2) -> T:
    """Retry transient failures using exponential backoff."""
    last_exception: Exception | None = None

    for attempt in range(1, max_attempts + 1):
        try:
            return operation()
        except Exception as exc:  # demo-level broad catch for retry boundary
            last_exception = exc
            metrics.retried += 1
            if attempt == max_attempts:
                break
            time.sleep(base_delay * (2 ** (attempt - 1)))

    raise RuntimeError(f"Operation failed after {max_attempts} attempts") from last_exception
