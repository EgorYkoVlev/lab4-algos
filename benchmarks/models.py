from dataclasses import dataclass, field
from statistics import mean, median


@dataclass
class BenchmarkResults:
    algorithm: str
    dataset: str
    size: int
    seed: int
    repeats_requested: int
    timeout: float
    times: list[float] = field(default_factory=list)
    status: str = "ok"
    error: str | None = None

    @property
    def repeats_completed(self) -> int:
        return len(self.times)

    @property
    def is_complete(self) -> bool:
        return self.status == "ok" and self.repeats_completed == self.repeats_requested

    @property
    def median(self) -> float | None:
        if not self.is_complete:
            return None
        return median(self.times)

    @property
    def mean(self) -> float | None:
        if not self.is_complete:
            return None
        return mean(self.times)

    @property
    def min(self) -> float | None:
        if not self.is_complete:
            return None
        return min(self.times)

    @property
    def max(self) -> float | None:
        if not self.is_complete:
            return None
        return max(self.times)
