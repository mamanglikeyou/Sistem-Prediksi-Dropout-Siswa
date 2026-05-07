# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Jaya Jaya Institut merupakan salah satu institusi pendidikan perguruan yang telah berdiri sejak tahun 2000. Hingga saat ini ia telah mencetak banyak lulusan dengan reputasi yang sangat baik. Akan tetapi, terdapat banyak juga siswa yang tidak menyelesaikan pendidikannya alias dropout.

Jumlah dropout yang tinggi ini tentunya menjadi salah satu masalah yang besar untuk sebuah institusi pendidikan. Oleh karena itu, Jaya Jaya Institut ingin mendeteksi secepat mungkin siswa yang mungkin akan melakukan dropout sehingga dapat diberi bimbingan khusus.

### Permasalahan Bisnis

1. **Tingginya angka dropout** — Meskipun mencetak banyak lulusan dengan reputasi yang sangat baik. Akan tetapi, terdapat banyak juga siswa yang tidak menyelesaikan pendidikannya alias dropout.
2. **Tidak adanya sistem deteksi dini** — Saat ini belum ada mekanisme yang dapat mengidentifikasi siswa berpotensi dropout sejak awal, sehingga intervensi bimbingan terlambat dilakukan.
3. **Kurangnya pemahaman terhadap faktor penyebab** — Institusi belum memiliki gambaran yang jelas tentang faktor-faktor utama yang memengaruhi keputusan siswa untuk dropout.

### Cakupan Proyek

1. Melakukan analisis data eksplorasi (EDA) untuk memahami karakteristik dan pola pada data siswa.
2. Membangun model machine learning (Random Forest Classifier) untuk memprediksi potensi dropout siswa.
3. Membuat business dashboard menggunakan Looker Studio untuk memonitor performa siswa.
4. Mengembangkan prototype sistem prediksi menggunakan Streamlit yang dapat diakses secara online.

### Persiapan

Sumber data: [data.csv](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/data.csv)

Dataset terdiri dari 4424 baris dan 37 kolom, mencakup:

- **Informasi demografis**: usia, gender, status perkawinan, kewarganegaraan
- **Informasi pendaftaran**: jalur masuk, urutan pilihan, program studi
- **Latar belakang keluarga**: kualifikasi dan pekerjaan orang tua
- **Keuangan**: status pembayaran uang kuliah, beasiswa, debitur
- **Performa akademik**: jumlah mata kuliah (credited, enrolled, evaluations, approved, grade) semester 1 & 2
- **Indikator ekonomi makro**: unemployment rate, inflation rate, GDP
- **Target variabel**: `Status` (Graduate, Dropout, Enrolled)

#### Setup environment:

1. Buka terminal atau PowerShell.

2. Buat sebuah folder baru bernama `proyek_dropout_prediction` dengan menjalankan perintah berikut.

```
mkdir proyek_dropout_prediction
```

3. Pindah ke folder tersebut menggunakan perintah berikut.

```
cd proyek_dropout_prediction
```

4. Buat sebuah virtual environment dengan menjalankan perintah berikut.

```
pipenv install
```

5. Aktifkan virtual environment dengan menjalankan perintah berikut.

```
pipenv shell
```

6. Instal semua library yang dibutuhkan menggunakan perintah berikut.

```
pip install -r requirements.txt
```

7. Buka jupyter-notebook dengan menjalankan perintah berikut.

```
jupyter-notebook .
```

8. Jalankan semua cell pada `notebook.ipynb` untuk menghasilkan model artifacts (`model.joblib`, `scaler.joblib`) dan data dashboard (`dashboard_data.csv`).

## Business Dashboard

Dashboard dibuat menggunakan **Google Looker Studio** untuk membantu Jaya Jaya Institut memahami data dan memonitor performa siswa. Dashboard menampilkan 5 visualisasi utama yang informatif:

1. **Scorecard KPI** — Total siswa, dropout rate (%), dan graduate rate (%)
2. **Pie Chart** — Distribusi status siswa (Graduate vs Dropout vs Enrolled)
3. **Bar Chart** — Dropout rate per program studi (Course)
4. **Bar Chart** — Rata-rata mata kuliah approved semester 1 & 2 berdasarkan status
5. **Bar Chart** — Dropout rate berdasarkan status beasiswa

Link dashboard: [https://datastudio.google.com/reporting/4682a376-05ad-405f-8818-17f7cb81f36b]

## Menjalankan Sistem Machine Learning

Prototype sistem machine learning dibuat menggunakan **Streamlit** dan dapat dijalankan secara lokal maupun melalui Streamlit Community Cloud.

### Menjalankan secara lokal:

1. Pastikan virtual environment sudah aktif dan semua dependency terinstal.
2. Pastikan file `model.joblib`, `scaler.joblib`, `feature_names.csv`, dan `feature_importance.csv` sudah di-generate dari notebook.
3. Jalankan perintah berikut:

```
streamlit run app.py
```

4. Aplikasi akan terbuka di browser pada alamat `http://localhost:8501`

### Akses secara online (Streamlit Community Cloud):

Link prototype: [https://sistem-prediksi-siswa.streamlit.app/]

## Performa Model Machine Learning

Model **Random Forest** yang dibangun telah dievaluasi dan menunjukkan performa yang sangat baik:

- **Accuracy (93.11%)**: Menunjukkan bahwa secara keseluruhan, model mampu mengklasifikasikan 93.11% data siswa dengan benar ke dalam kategori yang tepat (Graduate, Dropout, atau Enrolled).
- **F1-Score (91.17%)**: Metrik ini merupakan rata-rata harmonik dari *Precision* dan *Recall*. Nilai 91.17% menunjukkan bahwa model sangat seimbang; mampu mendeteksi siswa berisiko dropout dengan akurat sekaligus meminimalkan kesalahan prediksi pada siswa yang sebenarnya aman.
- **AUC-ROC (97.21%)**: Menandakan bahwa model memiliki kemampuan yang sangat luar biasa dan andal dalam membedakan kelas siswa yang berpotensi dropout dan tidak.
- **CV F1-Score (87.62% ±1.63%)**: Hasil pengujian silang (*Cross-Validation*) ini menunjukkan bahwa model stabil dan tidak *overfitting*, sehingga performanya diprediksi tetap konsisten saat menghadapi data baru.

## Conclusion

Berdasarkan analisis data dan pemodelan yang telah dilakukan, berikut kesimpulan dari proyek ini:

1. **Dropout rate Jaya Jaya Institut cukup tinggi** — Dari 4424 siswa, 1421 (32.1%) berstatus dropout, 2209 (49.9%) graduate, dan 794 (17.9%) masih enrolled. Angka dropout ini perlu menjadi perhatian serius.

2. **Performa akademik adalah faktor paling dominan** — Fitur-fitur terkait jumlah mata kuliah yang disetujui (approved) dan nilai (grade) di semester 1 dan 2 memiliki feature importance tertinggi. Siswa yang lulus lebih sedikit mata kuliah di semester awal cenderung dropout.

3. **Faktor keuangan berpengaruh signifikan** — Siswa yang tidak membayar uang kuliah tepat waktu (`Tuition_fees_up_to_date = 0`) memiliki dropout rate jauh lebih tinggi dibanding yang membayar tepat waktu.

4. **Beasiswa membantu mengurangi dropout** — Siswa pemegang beasiswa (`Scholarship_holder = 1`) memiliki dropout rate lebih rendah dibanding yang tidak.

5. **Usia saat pendaftaran berpengaruh** — Siswa yang mendaftar di usia lebih tua cenderung memiliki risiko dropout lebih tinggi.

6. **Model Random Forest berhasil dibangun** dengan tingkat akurasi yang tinggi (93.11%) dalam mendeteksi siswa berpotensi dropout, menggunakan `class_weight='balanced'` dan hyperparameter tuning via `RandomizedSearchCV`.

### Rekomendasi Action Items

Berikut rekomendasi yang dapat diikuti oleh Jaya Jaya Institut untuk mengurangi angka dropout:

- **Implementasi sistem early warning berbasis ML** — Deploy prototype Streamlit yang telah dibuat untuk mendeteksi siswa berpotensi dropout sejak semester pertama. Data performa akademik semester 1 sudah cukup untuk memberikan prediksi awal.

- **Program bimbingan akademik intensif** — Berikan mentoring atau tutorial tambahan kepada siswa yang memiliki jumlah mata kuliah approved rendah di semester 1. Performa semester awal terbukti menjadi prediktor kuat dropout.

- **Perluas program beasiswa dan bantuan keuangan** — Data menunjukkan bahwa pemegang beasiswa memiliki dropout rate lebih rendah. Institusi perlu memperluas akses beasiswa, terutama bagi siswa dari keluarga kurang mampu atau yang menunggak pembayaran.

- **Monitoring pembayaran uang kuliah** — Buat sistem notifikasi dan konseling keuangan bagi siswa yang terlambat membayar uang kuliah. Status tunggakan berkorelasi kuat dengan dropout.

- **Perhatian khusus pada siswa usia lebih tua** — Siswa yang mendaftar di usia di atas rata-rata mungkin memiliki tanggung jawab tambahan (pekerjaan, keluarga). Sediakan fleksibilitas jadwal atau program pembelajaran jarak jauh untuk mendukung mereka.

## Isi repositori

| File                     | Keterangan                                                                          |
| ------------------------ | ----------------------------------------------------------------------------------- |
| `notebook.ipynb`         | Notebook analisis: EDA, pra-pemrosesan, pelatihan Random Forest, ekspor artefak ML  |
| `data.csv`               | Dataset mentah siswa (4424 baris, 37 fitur)                                         |
| `app.py`                 | Aplikasi Streamlit: formulir input, prediksi, probabilitas, dan panel faktor risiko |
| `requirements.txt`       | Dependensi Python beserta versi untuk menjalankan notebook dan `app.py`             |
| `feature_names.csv`      | Daftar dan urutan nama fitur yang dipakai model                                     |
| `feature_importance.csv` | Nilai feature importance model (untuk lima sinyal terkuat di antarmuka)             |
| `dashboard_data.csv`     | Data turunan untuk Business Dashboard (Looker Studio)                               |
| `model.joblib`           | Model Random Forest terbaik setelah tuning                                          |
| `scaler.joblib`          | Objek `StandardScaler` yang dipasangkan dengan model                                |

---
