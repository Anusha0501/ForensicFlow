
# 🛡️ ForenFlow  
### ESI Ingestion & Metadata QC Pipeline for eDiscovery Operations  
*(Python · Streamlit · Tesseract OCR · PDF2Image · SQLite · Open Source)*

ForenFlow is a lightweight **eDiscovery-style DataOps pipeline** that automates the ingestion, metadata extraction, file format normalization, quality control and review of **Electronically Stored Information (ESI)** such as PDFs, DOCX, emails, and scanned documents.

It simulates real-world legal data workflows used in document review platforms like Relativity and Consilio’s proprietary systems.

---

## 🎯 Core Objectives
✔ Extract metadata from heterogeneous file types  
✔ Preserve **chain-of-custody** via SHA-256 hashing  
✔ Detect issues via **automated Quality Control (QC)**  
✔ Convert files into review-ready formats (PDF/TIFF)  
✔ View everything through a searchable **Streamlit dashboard**  
✔ Maintain shift handover logs & SOP compliance  

---

## 📂 Architecture Overview

```

```
       ┌────────────────────────────────────────┐
       │         ESI Raw Input (files)           │
       └───────────────┬────────────────────────┘
                       │
                       ▼
       ┌────────────────────────────────────────┐
       │ Ingestion: Hashing + Manifest Generation│
       └───────────────┬────────────────────────┘
                       │
                       ▼
```

┌─────────────────────────────────────────────────────────┐
│  Metadata Extraction + OCR (PDF/Image/Text/Email)        │
└───────────────┬──────────────┬──────────────────────────┘
│              │
▼              ▼
QC Report Flags   Normalized Preview Assets
│              │
└──────┬───────┘
▼
Review Dashboard (Streamlit UI)

```

---

## 🚀 Features

| Feature | Description |
|--------|-------------|
| ✅ File Ingestion | Supported: PDF, DOCX, TXT, EML, PNG, JPG, TIFF |
| 🔐 Chain-of-Custody | SHA-256 hash tracking for all files |
| 🏷 Metadata Extraction | PDF metadata, DOCX core properties, Email headers |
| ✨ OCR | Extract text from scanned images/PDFs |
| 🔄 Format Conversion | Image ↔ PDF conversion, page extraction |
| ✅ QC Checks | Missing metadata, duplicates, errors |
| 📊 Review Dashboard | Inspect metadata & QC flags visually |
| 📝 SOP + Logs | Shift handover & reproducibility |

---

## 🛠️ Tech Stack

- **Python 3.10+**
- Streamlit UI
- PyPDF2, python-docx, pdf2image, pytesseract
- pandas
- SQLite (optional)
- Docker support for reproducibility

---

## 📦 Folder Structure

```

esi-ingestion/
├─ data/                 # raw sample input files
├─ outputs/              # processed artifacts
├─ logs/                 # handover logs
├─ src/
│  ├─ modules/           # ingestion, metadata, OCR, QC logic
│  └─ app_streamlit.py   # dashboard
├─ requirements.txt
├─ SOP.md
└─ README.md

````

---

## ⚙️ Setup & Installation

### 1️⃣ Clone Repo
```bash
git clone https://github.com/Anusha0501/forenflow.git
cd forenflow
````

### 2️⃣ Install System Dependencies

```bash
# Ubuntu/Debian
sudo apt install -y tesseract-ocr poppler-utils
```

### 3️⃣ Python Environment

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

---

## ▶️ Run the Pipeline

1️⃣ Ingest files

```bash
python -m src.modules.ingest --input_dir data --out_dir outputs
```

2️⃣ Extract metadata

```bash
python -m src.modules.extract_meta outputs/raw outputs/metadata_summary.json
```

3️⃣ Run QC

```bash
python - <<PY
from src.modules.qc import basic_qc
basic_qc("outputs/manifest.json","outputs/metadata_summary.json","outputs/qc_report.json")
PY
```

4️⃣ Launch Dashboard

```bash
streamlit run src/app_streamlit.py
```

---

## ✅ Example Outputs

| Output File             | Purpose                              |
| ----------------------- | ------------------------------------ |
| `manifest.json`         | File inventory + hashes              |
| `metadata_summary.json` | Extracted metadata                   |
| `qc_report.json`        | Flags issues (missing metadata etc.) |

---

## 📑 SOP & Shift Handover

See: **SOP.md**
Includes:

* Procedures for daily processing
* QC escalation rules
* Handover log template
  → Demonstrates real DataOps workflow behavior ✅

---

## 🧭 Roadmap / Future Work

* Email `.msg` parser support 🔜
* Multi-threaded ingestion for scalability
* Duplicate detection with fuzzy match
* Export to legal review formats (DAT/OPT)
* Authentication & role-based access control

---

## 🙋‍♀️ Author

**Anusha Singh**

* Final-year B.Tech CSE | DataOps & Software Engineer
* 🔗 GitHub: [https://github.com/Anusha0501](https://github.com/Anusha0501)
* 🔗 LinkedIn: [https://www.linkedin.com/in/anusha-singh01](https://www.linkedin.com/in/anusha-singh01)

---

## ⭐ Why This Project Matters

ForenFlow aligns directly with **eDiscovery DataOps** workflows used in leading legal-tech organizations like **Consilio**:

> *Structured data handling • metadata integrity • chain-of-custody • QC • review enablement*

This is a career-aligned project demonstrating strong operational discipline and real industry value 💼

