# app/routes/ingest.py
from fastapi import APIRouter, UploadFile, File, Depends
from app.services.manuals_services import ManualsService
from app.repositories.manuals_repository import ManualsRepository
from app.config.collections.mongo import manuals_collection

router = APIRouter()


# Dependency injector for service
def get_manual_service():
    repository = ManualsRepository(manuals_collection)
    service = ManualsService(repository)
    return service


@router.post("/")
async def ingest_pdf(
    file: UploadFile = File(...), service: ManualsService = Depends(get_manual_service)
):
    manual = await service.ingest_pdf(file)
    return {"message": "PDF ingested", "toc": [item.dict() for item in manual.toc]}
