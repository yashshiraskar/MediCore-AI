
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.app.database.session import get_db
from backend.app.models import Document, Patient
from backend.app.services.pdf_extractor import extract_text_from_pdf


router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)

STORAGE_DIR = Path("storage/documents")
MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/upload/{patient_id}")
async def upload_document(
    patient_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    patient = db.get(Patient, patient_id)

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient not found"
        )

    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    file_content = await file.read(MAX_FILE_SIZE + 1)

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the 10 MB limit"
        )

    if not file_content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    unique_filename = f"{uuid4()}.pdf"
    file_path = STORAGE_DIR / unique_filename

    file_path.write_bytes(file_content)

    try:
        extracted_text = extract_text_from_pdf(str(file_path))

        document = Document(
            patient_id=patient_id,
            file_name=Path(file.filename).name,
            file_path=str(file_path),
            file_type="application/pdf",
            extracted_text=extracted_text
        )

        db.add(document)
        db.commit()
        db.refresh(document)

    except Exception:
        db.rollback()
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Failed to process and save document"
        )

    finally:
        await file.close()

    return {
        "message": "Document uploaded and processed successfully",
        "document_id": document.id,
        "patient_id": document.patient_id,
        "file_name": document.file_name,
        "file_path": document.file_path,
        "extracted_text_length": len(extracted_text)
    }