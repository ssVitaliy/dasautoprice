from datetime import date
from sqlmodel import SQLModel, Field


class CarPrice(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    brand: str = Field(index=True, max_length=100)
    model: str = Field(index=True, max_length=100)
    year: str = Field(index=True)
    price: float
    recorded_at: date = Field(default_factory=date.today, index=True)
