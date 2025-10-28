import argparse
import os
import shutil
from pathlib import Path
from utils import sha256, ensure_dir, write_json, now_ts

SUPPORTED = [".pdf", ".docx", ".doc", ".txt", ".eml", ".msg", ".png", ".jpg", ".jpeg", ".tif", ".tiff"]

def ingest(input_dir, out_dir):
    ensure_dir(out_dir)
    manifest = []
    input_dir = Path(input_dir)
    for p in input_dir.rglob('*'):
        if p.is_file() and p.suffix.lower() in SUPPORTED:
            new_path = Path(out_dir) / "raw" / p.name
            ensure_dir(new_path.parent)
            shutil.copy2(p, new_path)
            filehash = sha256(new_path)
            meta = {
                "original_name": str(p.relative_to(input_dir)),
                "stored_path": str(new_path),
                "sha256": filehash,
                "ingested_at": now_ts()
            }
            manifest.append(meta)
    manifest_path = Path(out_dir) / "manifest.json"
    write_json(manifest_path, manifest)
    print(f"Ingested {len(manifest)} files. Manifest at {manifest_path}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input_dir", required=True)
    ap.add_argument("--out_dir", required=True)
    args = ap.parse_args()
    ingest(args.input_dir, args.out_dir)
