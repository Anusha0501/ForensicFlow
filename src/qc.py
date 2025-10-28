import pandas as pd
from pathlib import Path
from utils import write_json

def run_qc(manifest_path, metadata_path, out_dir):
    manifest = pd.read_json(manifest_path)
    with open(metadata_path, "r", encoding="utf-8") as f:
        meta = pd.json_normalize(json.load(f))
    # Basic example QC: missing metadata fields
    report = []
    for idx, row in manifest.iterrows():
        mp = meta[meta['file'].str.contains(row['stored_path'])]
        missing_meta = False
        if mp.empty:
            missing_meta = True
        report.append({
            "file": row['stored_path'],
            "sha256": row['sha256'],
            "missing_metadata": missing_meta
        })
    write_json(Path(out_dir) / "qc_report.json", report)
    print("QC complete. Report at", Path(out_dir)/"qc_report.json")
