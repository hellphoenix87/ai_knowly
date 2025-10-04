from io import BytesIO
import os
import fitz
from typing import List
from app.models.manuals import TOCEntry


class PDFParser:
    def __init__(self, pdf_source: str | BytesIO):
        if isinstance(pdf_source, (str, os.PathLike)):
            self.doc = fitz.open(pdf_source)
        else:
            self.doc = fitz.open(stream=pdf_source.read(), filetype="pdf")

    def extract_toc_lines(self) -> List[str]:
        toc_lines = []
        found_toc = False
        for i in range(min(10, len(self.doc))):
            text = self.doc[i].get_text("text")
            for line in text.splitlines():
                line = line.strip()
                if not line:
                    continue
                if found_toc:
                    if line.lower().startswith("chapter") or line.lower().startswith(
                        "section"
                    ):
                        break
                    toc_lines.append(line)
                elif "table of contents" in line.lower():
                    found_toc = True
        return toc_lines

    def parse_toc(self) -> List[TOCEntry]:
        toc_lines = self.extract_toc_lines()
        toc_entries = []
        for line in toc_lines:
            parts = line.split()
            if parts and parts[-1].isdigit():
                page = int(parts[-1])
                title = " ".join(parts[:-1]).strip(" .\t")
                # Skip empty titles and unwanted entries
                if not title or title.lower().startswith(
                    ("page", "figure", "document")
                ):
                    continue
                toc_entries.append(
                    TOCEntry(
                        title=title,
                        start_page=page,
                    )
                )
        return toc_entries
