import csv
import io
from datetime import date
from collections.abc import Iterable
from sqlmodel import Session, select

from ..models import CarPrice
from ..schemas import CsvImportResult


REQUIRED_COLUMNS = {"brand", "model", "year", "price", "recorded_at"}


def export_records_to_csv(records: Iterable[CarPrice]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "brand", "model", "year", "price", "recorded_at"])

    for record in records:
        writer.writerow(
            [
                record.id,
                record.brand,
                record.model,
                record.year,
                record.price,
                record.recorded_at.isoformat(),
            ]
        )

    return output.getvalue()


def import_records_from_csv_text(session: Session, csv_text: str) -> CsvImportResult:
    inserted = 0
    skipped = 0
    errors: list[str] = []

    reader = csv.DictReader(io.StringIO(csv_text))
    fieldnames = set(reader.fieldnames or [])

    missing = REQUIRED_COLUMNS - fieldnames
    if missing:
        return CsvImportResult(
            inserted=0,
            skipped=0,
            errors=[f"Missing required columns: {', '.join(sorted(missing))}"],
        )

    for line_number, row in enumerate(reader, start=2):
        try:
            brand = str(row["brand"]).strip()
            model = str(row["model"]).strip()
            year = int(str(row["year"]).strip())
            price = float(str(row["price"]).strip())
            recorded_at = date.fromisoformat(str(row["recorded_at"]).strip())

            if not brand or not model:
                skipped += 1
                errors.append(f"Line {line_number}: brand/model cannot be empty")
                continue

            existing = session.exec(
                select(CarPrice).where(
                    CarPrice.brand == brand,
                    CarPrice.model == model,
                    CarPrice.year == year,
                    CarPrice.price == price,
                    CarPrice.recorded_at == recorded_at,
                )
            ).first()

            if existing:
                skipped += 1
                continue

            record = CarPrice(
                brand=brand,
                model=model,
                year=year,
                price=price,
                recorded_at=recorded_at,
            )
            session.add(record)
            inserted += 1

        except Exception as exc:
            skipped += 1
            errors.append(f"Line {line_number}: {exc}")

    session.commit()

    return CsvImportResult(inserted=inserted, skipped=skipped, errors=errors)
