# convert_notebooks.py
import os
import nbformat
from nbconvert import HTMLExporter

NOTEBOOK_DIR = "notebooks"
OUT_DIR = "rendered"

def convert_all():
    os.makedirs(OUT_DIR, exist_ok=True)
    html_exporter = HTMLExporter()
    # Conserva las salidas (outputs) tal y como están en el notebook
    html_exporter.exclude_output_prompt = False
    html_exporter.exclude_input_prompt = False

    for fname in sorted(os.listdir(NOTEBOOK_DIR)):
        if not fname.endswith(".ipynb"):
            continue
        inpath = os.path.join(NOTEBOOK_DIR, fname)
        print(f"Convirtiendo {inpath} ...")
        nb = nbformat.read(inpath, as_version=4)
        (body, resources) = html_exporter.from_notebook_node(nb)
        outname = fname.rsplit(".ipynb", 1)[0] + ".html"
        outpath = os.path.join(OUT_DIR, outname)
        with open(outpath, "w", encoding="utf-8") as f:
            f.write(body)
        print(f" -> {outpath}")

if __name__ == "__main__":
    convert_all()
    print("Conversión completada.")
