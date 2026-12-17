"""Server-approved explanation limits and tariff period."""

from dataclasses import dataclass
from datetime import datetime

from app.application.llm_port import ExplanationProvider


@dataclass(frozen=True, slots=True)
class ExplanationProfile:
    provider: ExplanationProvider
    budget_micros: int
    currency: str
    tariff_ref: str
    period_start: datetime
    period_end: datetime
    input_rate_micros: int
    output_rate_micros: int
    context_limit: int = 24000
    output_tokens: int = 4096
    request_limit: int | None = None

    def __post_init__(self) -> None:
        if self.request_limit is not None:
            if self.request_limit < 1 or any((self.budget_micros, self.input_rate_micros, self.output_rate_micros)):
                raise ValueError("Invalid free tier limits")
        elif not 0 < self.budget_micros <= 10**12:
            raise ValueError("Invalid explanation budget")
        if len(self.currency) != 3 or not self.tariff_ref:
            raise ValueError("Invalid explanation budget")
        if not self.period_start.tzinfo or not self.period_end.tzinfo or self.period_end <= self.period_start:
            raise ValueError("Invalid budget period")
        if not 0 < self.output_tokens < self.context_limit <= 272000:
            raise ValueError("Invalid explanation context limits")
        if min(self.input_rate_micros, self.output_rate_micros) < 0:
            raise ValueError("Invalid tariff")

    def reservation(self, input_upper: int) -> int:
        # Prices are micro units per million tokens. Round in the conservative direction.
        due = input_upper * self.input_rate_micros + self.output_tokens * self.output_rate_micros
        return (due + 999999) // 1000000
