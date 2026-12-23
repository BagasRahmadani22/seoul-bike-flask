"""Server Flask untuk Seoul Bike versi 3D. Jalankan dengan: python app.py"""

import json
from pathlib import Path

from flask import Flask, jsonify, render_template

app = Flask(__name__)
app.json.sort_keys = False  # urutan data dibiarkan sama seperti di file

# Dataset dibaca sekali saat server mulai, supaya setiap permintaan dijawab cepat
FILE_DATASET = Path(__file__).resolve().parent / "data" / "seoul_bike.json"
DATASET = json.loads(FILE_DATASET.read_text(encoding="utf-8"))


@app.get("/")
def halaman_utama():
    """Mengirim halaman aplikasi."""
    return render_template("index.html")


@app.get("/api/dataset")
def api_dataset():
    """REST API: mengirim dataset dalam format JSON."""
    return jsonify(DATASET)


if __name__ == "__main__":
    # Port 8000 dipilih karena port 5000 sering sudah dipakai di Mac
    app.run(host="127.0.0.1", port=8000)
