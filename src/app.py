import streamlit as st
import json
from pathlib import Path

st.set_page_config(page_title="ESI Review Dashboard", layout="wide")

st.title("ESI Ingestion & Metadata Review")

manifest_file = st.text_input("Manifest path", "outputs/manifest.json")
if Path(manifest_file).exists():
    with open(manifest_file, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    st.write(f"Files ingested: {len(manifest)}")
    for m in manifest:
        st.subheader(Path(m['stored_path']).name)
        st.write("SHA256:", m['sha256'])
        # show preview if text extracted, or link to file
        st.write("Stored path:", m['stored_path'])
        if st.button(f"Open metadata for {Path(m['stored_path']).name}"):
            meta_path = Path(m['stored_path']).parent.parent / "metadata_summary.json"
            if meta_path.exists():
                with open(meta_path, "r", encoding="utf-8") as f:
                    md = json.load(f)
                st.json(md)
            else:
                st.warning("No metadata file found.")
