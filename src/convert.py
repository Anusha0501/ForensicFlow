from pdf2image import convert_from_path
from pathlib import Path
import img2pdf
from PIL import Image

def pdf_to_images(pdf_path, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    images = convert_from_path(str(pdf_path))
    saved = []
    for i, img in enumerate(images):
        p = out_dir / f"{pdf_path.stem}_page_{i+1}.png"
        img.save(p, "PNG")
        saved.append(str(p))
    return saved

def images_to_pdf(image_paths, out_pdf):
    with open(out_pdf, "wb") as f:
        f.write(img2pdf.convert(image_paths))
