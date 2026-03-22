from collections import defaultdict

from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from ..deps import session_dep
from ..models import CarPrice
from ..schemas import PricePoint

router = APIRouter(prefix="/api", tags=["public"])


@router.get("/cars/metadata")
def get_cars_metadata(
    session: Session = Depends(session_dep),
) -> dict[str, dict[str, list[int]]]:
    records = session.exec(
        select(CarPrice.brand, CarPrice.model, CarPrice.year).distinct()
    ).all()

    metadata: dict[str, dict[str, set[int]]] = defaultdict(lambda: defaultdict(set))

    for brand_raw, model_raw, year_raw in records:
        brand = str(brand_raw)
        model = str(model_raw)
        year = int(year_raw)
        metadata[brand][model].add(year)

    result: dict[str, dict[str, list[int]]] = {}
    for brand, models in metadata.items():
        result[brand] = {}
        for model, years in models.items():
            result[brand][model] = sorted(years)

    return dict(sorted(result.items()))


@router.get("/prices/{brand}/{model}/{year}", response_model=list[PricePoint])
def get_price_history(
    brand: str,
    model: str,
    year: int,
    session: Session = Depends(session_dep),
) -> list[PricePoint]:
    records = session.exec(
        select(CarPrice)
        .where(CarPrice.brand == brand)
        .where(CarPrice.model == model)
        .where(CarPrice.year == year)
        .order_by(CarPrice.recorded_at.asc())
    ).all()

    return [
        PricePoint(recorded_at=record.recorded_at, price=record.price)
        for record in records
    ]
