from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class TOCEntry(BaseModel):

    title: str
    start_page: Optional[int]

    class Config:
        frozen = True


TOCEntry.model_rebuild()


class ManualsDocument(BaseModel):
    manual_id: str
    title: str

    toc: List[TOCEntry]
    total_pages: int
    ingested_at: datetime

    class Config:
        frozen = True
