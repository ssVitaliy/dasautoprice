from datetime import date
from sqlmodel import Session

from app.db import engine
from app.models import CarPrice


rows = [
    CarPrice(brand="BMW", model="320i", year=2020, price=24500, recorded_at=date(2026, 1, 10)),
    CarPrice(brand="BMW", model="320i", year=2020, price=23900, recorded_at=date(2026, 2, 10)),
    CarPrice(brand="BMW", model="320i", year=2020, price=23500, recorded_at=date(2026, 3, 10)),
    CarPrice(brand="Audi", model="A4", year=2021, price=28900, recorded_at=date(2026, 1, 15)),
    CarPrice(brand="Audi", model="A4", year=2021, price=28200, recorded_at=date(2026, 2, 15)),
]

with Session(engine) as session:
    session.add_all(rows)
    session.commit()

print("Seeded")
