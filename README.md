# Seoul Bike versi 3D (Flask)

Versi 3D dari Tugas Besar Ilmu Data Lanjut: clustering penyewaan sepeda Seoul dengan K-Means, HAC, dan DBSCAN.

Flask mengirim halaman dan dataset. Preprocessing, clustering, upload CSV, dan visualisasi 3D dikerjakan di browser.

## Isi folder

- `app.py`: server Flask.
- `data/seoul_bike.json`: dataset yang dikirim lewat `/api/dataset`.
- `templates/index.html`: kerangka halaman.
- `static/css/style.css`: tampilan.
- `static/js/three.js`: library 3D.
- `static/js/mesin.js`: rumus K-Means, HAC, DBSCAN, dan metriknya.
- `static/js/dunia3d.js`: pemandangan 3D.
- `static/js/aplikasi.js`: pengambilan dataset, preprocessing, upload CSV, grafik, simulasi, dan verifikasi.

## Alamat yang tersedia

| Alamat | Fungsi |
|---|---|
| `GET /` | Halaman aplikasi |
| `GET /api/dataset` | Dataset dalam format JSON |

## Menjalankan di Mac atau Linux

```bash
cd seoul-bike-flask
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Di Windows, ganti baris kedua dan ketiga dengan `python -m venv .venv` dan `.venv\Scripts\activate`.

Buka http://127.0.0.1:8000 di browser. Tekan `Ctrl + C` di Terminal untuk berhenti.

## Menjalankan di server online

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

Dataset: Seoul Bike Sharing Demand, UCI Machine Learning Repository.
