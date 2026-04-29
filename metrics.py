from dataclasses import dataclass, asdict


@dataclass
class Metrics:
    processed: int = 0
    failed: int = 0
    retried: int = 0
    dead_lettered: int = 0
    duplicates: int = 0

    def snapshot(self) -> dict:
        return asdict(self)


metrics = Metrics()
