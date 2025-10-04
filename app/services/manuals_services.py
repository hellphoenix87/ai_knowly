from datetime import datetime, timezone
from io import BytesIO
import os
from fastapi import UploadFile
from app.ingestion.pdf_parser import PDFParser
from app.repositories.manuals_repository import ManualsRepository
from app.models.manuals import ManualsDocument

from dotenv import load_dotenv


load_dotenv()


class ManualsService:
    def __init__(self, repository: ManualsRepository):
        self.repository = repository

    async def ingest_pdf(self, file: UploadFile) -> ManualsDocument:

        file_bytes = await file.read()
        file_stream = BytesIO(file_bytes)

        parser = PDFParser(file_stream)
        toc_items = parser.parse_toc()
        manual = ManualsDocument(
            manual_id=file.filename.replace(" ", "_").lower(),
            title=file.filename,
            toc=toc_items,
            ingested_at=datetime.now(timezone.utc),
            version=1,
            total_pages=0,
        )

        self.repository.insert_manual(manual)

        # create_qdrant_collection()

        return manual
