import sys
from pathlib import Path
import json
from utils import write_json
from PyPDF2 import PdfReader
import docx

def extract_pdf_meta(path):
    try:
        reader = PdfReader(path)
        info = reader.metadata
        return {k.replace("/", ""): str(v) for k, v in info.items() if v is not None}
    except Exception as e:
        return {"error": str(e)}

def extract_docx_meta(path):
    try:
        doc = docx.Document(path)
        props = doc.core_properties
        return {
            "author": props.author,
            "created": str(props.created),
            "last_modified_by": props.last_modified_by,
            "title": props.title,
        }
    except Exception as e:
        return {"error": str(e)}

def main(in_dir, out_dir):
    in_dir = Path(in_dir)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for p in in_dir.rglob('*'):
        if p.suffix.lower() == ".pdf":
            meta = extract_pdf_meta(p)
        elif p.suffix.lower() in [".docx"]:
            meta = extract_docx_meta(p)
        else:
            meta = {"note": "unsupported file type for metadata extraction"}
        results.append({"file": str(p), "meta": meta})
    write_json(out_dir / "metadata_summary.json", results)
    print("Metadata extraction complete.")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
