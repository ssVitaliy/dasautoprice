from datetime import datetime
from io import BytesIO

from fastapi import APIRouter, Depends, File, UploadFile
from fastapi.responses import StreamingResponse
from sqlmodel import Session, select

from ..deps import session_dep, verify_admin_token
from ..models import CarPrice
from ..schemas import CsvImportResult
from ..utils.csv_tools import export_records_to_csv, import_records_from_csv_text

router = APIRouter(prefix="/api/admin", tags=["admin"])


@router.post("/import", response_model=CsvImportResult, dependencies=[Depends(verify_admin_token)])
async def import_csv(
    file: UploadFile = File(...),
    session: Session = Depends(session_dep),
) -> CsvImportResult:
    content = await file.read()
    csv_text = content.decode("utf-8")
    return import_records_from_csv_text(session, csv_text)


@router.get("/export", dependencies=[Depends(verify_admin_token)])
def export_csv(session: Session = Depends(session_dep)) -> StreamingResponse:
    records = session.exec(
        select(CarPrice).order_by(
            CarPrice.brand, CarPrice.model, CarPrice.year, CarPrice.recorded_at
        )
    ).all()

    csv_text = export_records_to_csv(records)
    filename = f"dasautoprice-export-{datetime.now().date().isoformat()}.csv"

    return StreamingResponse(
        BytesIO(csv_text.encode("utf-8")),
        media_type="text/csv",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
