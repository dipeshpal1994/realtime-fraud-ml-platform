from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class FraudDecision:
    transaction_id: str
    risk_score: float
    decision: str
    reasons: list[str]
    model_version: str = "rules-baseline-1"


class FraudService:
    def __init__(self) -> None:
        self.feedback: dict[str, bool] = {}

    def score(
        self, transaction_id: str, amount: float, country: str, device_age_days: int, velocity_1h: int
    ) -> dict[str, object]:
        score = 0.02
        reasons: list[str] = []
        if amount >= 3000:
            score += 0.40
            reasons.append("high_amount")
        if country in {"ZZ", "XX"}:
            score += 0.25
            reasons.append("high_risk_country")
        if device_age_days < 2:
            score += 0.18
            reasons.append("new_device")
        if velocity_1h >= 5:
            score += 0.25
            reasons.append("high_velocity")
        score = min(round(score, 4), 0.9999)
        decision = "decline" if score >= 0.8 else "review" if score >= 0.5 else "approve"
        return asdict(FraudDecision(transaction_id, score, decision, reasons))

    def record_feedback(self, transaction_id: str, confirmed_fraud: bool) -> dict[str, object]:
        self.feedback[transaction_id] = confirmed_fraud
        return {"transaction_id": transaction_id, "confirmed_fraud": confirmed_fraud, "accepted": True}
