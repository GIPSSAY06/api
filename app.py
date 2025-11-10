# app.py
import os
from flask import Flask, render_template, send_from_directory, jsonify

app = Flask(__name__, static_folder="static", template_folder="templates")

RENDERED_DIR = os.path.join(app.root_path, "rendered")

@app.route("/")
def index():
    # lista los archivos HTML convertidos
    files = []
    if os.path.isdir(RENDERED_DIR):
        files = sorted([f for f in os.listdir(RENDERED_DIR) if f.endswith(".html")])
    return render_template("index.html", notebooks=files)

@app.route("/view/<path:filename>")
def view_notebook(filename):
    # seguridad mínima: solo servir archivos dentro de rendered
    return send_from_directory(RENDERED_DIR, filename)

@app.route("/api/list")
def api_list():
    files = sorted([f for f in os.listdir(RENDERED_DIR) if f.endswith(".html")]) if os.path.isdir(RENDERED_DIR) else []
    return jsonify(files)

if __name__ == "__main__":
    # Servir en puerto 5000 (local)
    app.run(host="0.0.0.0", port=5000, debug=True)
