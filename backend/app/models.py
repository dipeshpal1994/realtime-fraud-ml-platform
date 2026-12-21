from pydantic import BaseModel, Field


class TransactionInput(BaseModel):
    transaction_id: str = Field(min_length=1, max_length=100)
    account_id: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0, le=10_000_000)
    country: str = Field(min_length=2, max_length=2)
    device_age_days: int = Field(ge=0, le=100_000)
    velocity_1h: int = Field(ge=0, le=100_000)


class FeedbackInput(BaseModel):
    confirmed_fraud: bool
