from app.observability.metrics import PerformanceMetrics


def test_record_performance():
    metrics = PerformanceMetrics()

    metrics.record("research", 1.0)
    metrics.record("research", 2.0)
    metrics.record("research", 3.0)

    result = metrics.summary("research")

    assert result["count"] == 3
    assert result["avg"] == 2.0
    assert result["min"] == 1.0
    assert result["max"] == 3.0
    assert result["p50"] == 2.0


def test_empty_metrics():
    metrics = PerformanceMetrics()

    assert metrics.summary("research") == {
        "count": 0
    }


def test_measure_context():
    metrics = PerformanceMetrics()

    with metrics.measure("research"):
        sum(range(1000))

    result = metrics.summary("research")

    assert result["count"] == 1
    assert result["avg"] >= 0
