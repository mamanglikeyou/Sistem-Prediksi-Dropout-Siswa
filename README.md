# Prediksi Dropout Siswa

---

Prototype **machine learning** berbasis [Streamlit](https://streamlit.io) untuk memperkirakan potensi **lulus (graduate)** vs **dropout** berdasarkan data akademik, demografis, dan indikator ekonomi.

**Aplikasi langsung (Streamlit Community Cloud):** _tempel URL Streamlit setelah deploy (mis. `https://xxxxx.streamlit.app`)_

---

## Isi repositori

| File                     | Keterangan                                            |
| ------------------------ | ----------------------------------------------------- |
| `app.py`                 | Antarmuka Streamlit: form, prediksi, indikator risiko |
| `requirements.txt`       | Daftar pustaka Python dengan versi                    |
| `model.joblib`           | Model Random Forest (inferensi)                       |
| `scaler.joblib`          | `StandardScaler` yang dipasangkan dengan model        |
| `feature_names.csv`      | Urutan nama fitur input model                         |
| `feature_importance.csv` | Skor importance (panel faktor risiko di aplikasi)     |

---

## Menjalankan lokal

**Prasyarat:** Python 3.9+ (disarankan 3.10 atau 3.11)

```bash
clone repository
cd REPO
python -m venv .venv
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

**macOS / Linux:**

```bash
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Buka: `http://localhost:8501`

---

## Sumber data & model

- Dataset referensi: [students_performance/data.csv](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/data.csv) — Dicoding Academy.
- Pelatihan model: **Random Forest** + penyetelan hyperparameter; binary **Dropout** vs **Graduate** (data _Enrolled_ tidak dipakai saat training).

---
