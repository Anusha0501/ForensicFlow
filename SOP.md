# SOP: ESI Ingestion Pipeline

## Daily Steps
1. Place new files under `data/incoming/`
2. Run ingestion:
   python -m src.modules.ingest --input_dir data/incoming --out_dir outputs
3. Run metadata extraction:
   python -m src.modules.extract_meta outputs/raw outputs/metadata_summary.json
4. Run OCR for scanned PDFs if needed:
   python - <<PY
   from src.modules.ocr import ocr_pdf
   ocr_pdf("outputs/raw/scanned.pdf", "outputs/extracted_text/scanned.json")
   PY
5. Run QC:
   python - <<PY
   from src.modules.qc import basic_qc
   basic_qc("outputs/manifest.json","outputs/metadata_summary.json","outputs/qc_report.json")
   PY
6. Update handover log: `logs/handover.csv` (columns: date,shift_in,shift_out,files_processed,errors,notes)

## Escalation
- If file hash mismatch or corrupted files: escalate to team lead with file path and manifest entries.
