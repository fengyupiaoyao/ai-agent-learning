from types import SimpleNamespace

from app.observability.cost import (
    CostTracker,
    ModelPricing,
)


def test_token_usage_aggregation():
    tracker = CostTracker()

    tracker.usage.add({
        "input_tokens": 1000,
        "output_tokens": 500,
        "total_tokens": 1500,
    })

    tracker.usage.add({
        "input_tokens": 2000,
        "output_tokens": 1000,
        "total_tokens": 3000,
    })

    assert tracker.usage.input_tokens == 3000
    assert tracker.usage.output_tokens == 1500
    assert tracker.usage.total_tokens == 4500


def test_record_ai_message():
    tracker = CostTracker()

    message = SimpleNamespace(
        usage_metadata={
            "input_tokens": 100,
            "output_tokens": 50,
            "total_tokens": 150,
        }
    )

    tracker.record_message(message)

    assert tracker.usage.total_tokens == 150


def test_estimate_cost():
    tracker = CostTracker()

    tracker.usage.add({
        "input_tokens": 1_000_000,
        "output_tokens": 500_000,
    })

    pricing = ModelPricing(
        input_price_per_million=1.0,
        output_price_per_million=4.0,
    )

    cost = tracker.estimate_cost(pricing)

    assert cost == 3.0
