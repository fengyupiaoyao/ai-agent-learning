from dataclasses import dataclass, field


@dataclass
class TokenUsage:
    input_tokens: int = 0
    output_tokens: int = 0
    total_tokens: int = 0

    def add(self, usage: dict):
        input_tokens = usage.get("input_tokens", 0)
        output_tokens = usage.get("output_tokens", 0)

        self.input_tokens += input_tokens
        self.output_tokens += output_tokens
        self.total_tokens += usage.get("total_tokens",
                                       input_tokens + output_tokens)

    def to_dict(self):
        return {
            "input_tokens": self.input_tokens,
            "output_tokens": self.output_tokens,
            "total_tokens": self.total_tokens,
        }


@dataclass
class ModelPricing:
    input_price_per_million: float
    output_price_per_million: float


@dataclass
class CostTracker:
    usage: TokenUsage = field(default_factory=TokenUsage)

    def record_message(self, message):
        """读取 LangChain AIMessage 的 usage_metadata。"""
        metadata = getattr(message, "usage_metadata", None)

        if not metadata:
            return

        self.usage.add({
            "input_tokens": metadata.get("input_tokens", 0),
            "output_tokens": metadata.get("output_tokens", 0),
            "total_tokens": metadata.get("total_tokens", 0),
        })

    def estimate_cost(self, pricing: ModelPricing) -> float:
        input_cost = (
            self.usage.input_tokens / 1_000_000 * pricing.input_price_per_million
        )

        output_cost = (
            self.usage.output_tokens / 1_000_000 * pricing.output_price_per_million
        )

        return input_cost + output_cost
