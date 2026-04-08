from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.api import deps
from app.database import crud, models
from app.services.pdf_generator import PDFGenerator
import io

router = APIRouter()
pdf_gen = PDFGenerator()

@router.get("/export")
def export_report(
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_user),
):
    """
    Generates a PDF containing User Profile, Weekly Stats, and Adaptive Plans.
    """
    # 1. Gather Data
    latest_session = crud.get_latest_session(db, user_id=current_user.id)
    adaptive_plan = crud.get_latest_adaptive_plan(db, user_id=current_user.id)
    weekly_stats = crud.get_weekly_stats(db, user_id=current_user.id) # Added this
    
    # 2. Generate PDF
    pdf_bytes = pdf_gen.create_report(
        user=current_user,
        session=latest_session,
        plan=adaptive_plan,
        weekly_stats=weekly_stats # Added this
    )
    
    # 3. Return as File Download
    return StreamingResponse(
        io.BytesIO(pdf_bytes),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=PhysioGuru_Report_{current_user.full_name}.pdf"}
    )