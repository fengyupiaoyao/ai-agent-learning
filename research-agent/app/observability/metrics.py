import time
from threading import Lock
from collections import defaultdict
from typing import Optional


class PerformanceMetrics:
    """简单的请求性能统计器。"""

    def __init__(self):
        self._records = defaultdict(list)
        self._lock = Lock()

    def record(self, name: str, duration: float):
        with self._lock:
            self._records[name].append(duration)

    def measure(self, name: str):
        """使用方式见下方示例。"""
        return _MeasureContext(self, name)

    def summary(self, name: str) -> dict:
        with self._lock:
            values = sorted(self._records.get(name, []))

        if not values:
            return {"count": 0}

        def percentile(p: float) -> float:
            index = round((len(values) - 1) * p)
            return values[index]

        return {
            "count": len(values),
            "avg": sum(values) / len(values),
            "min": values[0],
            "max": values[-1],
            "p50": percentile(0.50),
            "p95": percentile(0.95),
            "p99": percentile(0.99),
        }


class _MeasureContext:
    def __init__(self, metrics, name):
        self.metrics = metrics
        self.name = name
        self.start = None

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb):
        duration = time.perf_counter() - self.start
        self.metrics.record(self.name, duration)
        return False


performance_metrics = PerformanceMetrics()
