from datetime import date
from sqlmodel import SQLModel


class PricePoint(SQLModel):
    recorded_at: date
    price: float


class CsvImportResult(SQLModel):
    inserted: int
    skipped: int
    errors: list[str]
