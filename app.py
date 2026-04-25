import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(
    page_title="Prediksi Dropout Siswa - Jaya Jaya Institut",
    page_icon="🎓",
    layout="wide"
)


def inject_styles():
    st.markdown(
        """
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
        <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet" />
        <style>
        :root {
            --bg-start: #eef2ff;
            --bg-mid: #faf8ff;
            --bg-end: #fdf4f8;
            --ink: #0f172a;
            --muted: #64748b;
            --violet-600: #7c3aed;
            --violet-100: #ede9fe;
            --indigo-50: #eef2ff;
            --rose-100: #ffe4e6;
            --emerald-100: #d1fae5;
            --emerald-700: #047857;
            --rose-600: #e11d48;
            --card: rgba(255,255,255,0.85);
        }
        html, body, [class*="stApp"] {
            font-family: "Plus Jakarta Sans", "Segoe UI", system-ui, sans-serif !important;
        }
        .stApp {
            background: linear-gradient(165deg, var(--bg-start) 0%, var(--bg-mid) 42%, var(--bg-end) 100%) !important;
        }
        .stApp [data-testid="stHeader"] { background: transparent; }
        .block-container { padding-top: 1.2rem; max-width: 1280px; }
        h1, h2, h3 { letter-spacing: -0.02em; color: var(--ink) !important; }
        h1 { font-size: 2.1rem !important; }
        h2 { font-size: 1.35rem !important; }
        h3, .jj-section-title { font-size: 0.95rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.12em; color: #5b21b6 !important; }
        [data-baseweb="select"] > div, [data-baseweb="input"] { border-radius: 12px !important; }
        .stButton > button {
            background: linear-gradient(135deg, #7c3aed 0%, #6366f1 100%) !important;
            color: #fff !important; border: none !important; border-radius: 14px !important;
            font-weight: 600 !important; padding: 0.7rem 1.5rem !important; box-shadow: 0 8px 24px rgba(99,102,241,0.35) !important;
        }
        .stButton > button:hover { box-shadow: 0 10px 28px rgba(99,102,241,0.45) !important; }
        [data-testid="stMetricValue"] { font-size: 1.75rem !important; }
        [data-testid="stExpander"] { background: var(--card); border-radius: 16px; }
        .jj-hero { border-radius: 20px; padding: 1.6rem 1.75rem 1.4rem; margin-bottom: 1.25rem;
            background: linear-gradient(120deg, #4f46e5 0%, #7c3aed 45%, #a855f7 100%);
            color: #fff; box-shadow: 0 20px 50px -12px rgba(79, 70, 229, 0.45);
        }
        .jj-hero h1 { color: #fff !important; font-size: 1.65rem; margin: 0; font-weight: 700; }
        .jj-hero p { margin: 0.5rem 0 0; font-size: 0.95rem; opacity: 0.95; line-height: 1.5; }
        .jj-hero .badge { display: inline-block; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase;
            background: rgba(255,255,255,0.2); padding: 0.35rem 0.6rem; border-radius: 999px; margin-bottom: 0.5rem; }
        .jj-card { background: var(--card); border-radius: 18px; padding: 1.25rem 1.35rem; margin: 0 0 0.5rem; border: 1px solid rgba(255,255,255,0.6);
            box-shadow: 0 4px 24px -4px rgba(15, 23, 42, 0.08); backdrop-filter: blur(8px); }
        .jj-section-label { color: #5b21b6; font-size: 0.72rem; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; margin: 0 0 0.2rem; }
        .jj-footer { text-align: center; color: var(--muted); font-size: 0.8rem; margin-top: 1.5rem; }
        .jj-pill-ok { background: var(--emerald-100); color: var(--emerald-700); }
        .jj-pill-bad { background: var(--rose-100); color: var(--rose-600); }
        .jj-result { border-radius: 16px; padding: 1.1rem 1.2rem; margin: 0.5rem 0; border: 1px solid; }
        .jj-result.ok { background: #ecfdf5; border-color: #a7f3d0; color: #065f46; }
        .jj-result.bad { background: #fff1f2; border-color: #fecdd3; color: #9f1239; }
        .jj-result h3 { color: inherit !important; text-transform: none; letter-spacing: 0; font-size: 1.05rem; margin: 0; }
        .jj-result .big { font-size: 2.2rem; font-weight: 700; margin: 0.3rem 0 0; }
        .jj-factor { background: #fff; border-radius: 12px; padding: 0.7rem 0.9rem; margin: 0.4rem 0; border: 1px solid #e2e8f0; font-size: 0.9rem; }
        .jj-factor b { color: #3730a3; }
        .jj-metric-row { display: flex; gap: 0.75rem; }
        .jj-metric { flex: 1; background: #f8fafc; border-radius: 12px; padding: 0.9rem; text-align: center; border: 1px solid #e2e8f0; }
        .jj-metric .v { font-size: 1.4rem; font-weight: 700; color: #0f172a; }
        .jj-metric .k { font-size: 0.7rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.06em; }
        .jj-waiting { text-align: center; padding: 1.2rem; color: var(--muted); }
        .jj-crown { position: static; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def section_header(title, emoji=""):
    label = f"{emoji} {title}" if emoji else title
    st.markdown(
        f'<p class="jj-section-label">{label}</p>',
        unsafe_allow_html=True,
    )

@st.cache_resource
def load_artifacts():
    model = joblib.load('model.joblib')
    scaler = joblib.load('scaler.joblib')
    feature_names = pd.read_csv('feature_names.csv')['feature'].tolist()
    return model, scaler, feature_names

model, scaler, feature_names = load_artifacts()

FEATURE_LABELS = {
    "Marital_status": "Status perkawinan (kode)",
    "Application_mode": "Cara pendaftaran (kode)",
    "Application_order": "Urutan pilihan program (kode)",
    "Course": "Program studi (kode)",
    "Daytime_evening_attendance": "Kuliah: siang atau malam",
    "Previous_qualification": "Kualifikasi sebelumnya (kode)",
    "Previous_qualification_grade": "Nilai kualifikasi sebelumnya",
    "Nacionality": "Kewarganegaraan (kode)",
    "Mothers_qualification": "Pendidikan ibu (kode)",
    "Fathers_qualification": "Pendidikan ayah (kode)",
    "Mothers_occupation": "Pekerjaan ibu (kode)",
    "Fathers_occupation": "Pekerjaan ayah (kode)",
    "Admission_grade": "Nilai masuk (admission grade)",
    "Displaced": "Pindahan / tergeser (ya/tidak)",
    "Educational_special_needs": "Kebutuhan pendidikan khusus (ya/tidak)",
    "Debtor": "Status debitur (ya/tidak)",
    "Tuition_fees_up_to_date": "Uang kuliah lunas",
    "Gender": "Jenis kelamin",
    "Scholarship_holder": "Pemegang beasiswa",
    "Age_at_enrollment": "Usia saat mendaftar",
    "International": "Mahasiswa internasional (ya/tidak)",
    "Curricular_units_1st_sem_credited": "SKS diakui (semester 1)",
    "Curricular_units_1st_sem_enrolled": "Jumlah mata kuliah diambil (semester 1)",
    "Curricular_units_1st_sem_evaluations": "Jumlah evaluasi (semester 1)",
    "Curricular_units_1st_sem_approved": "Jumlah mata kuliah lulus (semester 1)",
    "Curricular_units_1st_sem_grade": "Rata-rata nilai mata kuliah (semester 1)",
    "Curricular_units_1st_sem_without_evaluations": "MK tanpa evaluasi (semester 1)",
    "Curricular_units_2nd_sem_credited": "SKS diakui (semester 2)",
    "Curricular_units_2nd_sem_enrolled": "Jumlah mata kuliah diambil (semester 2)",
    "Curricular_units_2nd_sem_evaluations": "Jumlah evaluasi (semester 2)",
    "Curricular_units_2nd_sem_approved": "Jumlah mata kuliah lulus (semester 2)",
    "Curricular_units_2nd_sem_grade": "Rata-rata nilai mata kuliah (semester 2)",
    "Curricular_units_2nd_sem_without_evaluations": "MK tanpa evaluasi (semester 2)",
    "Unemployment_rate": "Tingkat pengangguran (%)",
    "Inflation_rate": "Tingkat inflasi (%)",
    "GDP": "Indikator GDP",
    "Sem1_approved_ratio": "Proporsi MK lulus terhadap yang diambil (semester 1)",
    "Sem2_approved_ratio": "Proporsi MK lulus terhadap yang diambil (semester 2)",
}


def user_friendly_value(feature_name, raw_value):
    if raw_value is None or raw_value == "N/A":
        return "—"
    try:
        fv = float(raw_value)
    except (TypeError, ValueError):
        return str(raw_value)
    if np.isnan(fv):
        return "—"
    is_binary_01 = int(fv) in (0, 1) and feature_name in (
        "Gender", "Debtor", "Tuition_fees_up_to_date", "Scholarship_holder",
        "Displaced", "Daytime_evening_attendance", "International",
        "Educational_special_needs",
    )
    b = int(fv) if is_binary_01 else None

    if feature_name in ("Sem1_approved_ratio", "Sem2_approved_ratio"):
        return f"{fv * 100:.1f}% dari mata kuliah yang diambil"
    if feature_name in ("Admission_grade", "Previous_qualification_grade"):
        return f"{fv:.2f} poin"
    if "grade" in feature_name and "Curricular" in feature_name:
        return f"{fv:.2f} (rata-rata nilai)"
    if feature_name in ("Unemployment_rate", "Inflation_rate", "GDP"):
        return f"{fv:.2f}"
    if feature_name == "Gender" and b is not None:
        return "Laki-laki" if b == 1 else "Perempuan"
    if feature_name == "Debtor" and b is not None:
        return "Ya (status debitur)" if b == 1 else "Tidak"
    if feature_name == "Tuition_fees_up_to_date" and b is not None:
        return "Ya (lunas / sesuai jadwal)" if b == 1 else "Belum / menunggak"
    if feature_name == "Scholarship_holder" and b is not None:
        return "Ya" if b == 1 else "Tidak"
    if feature_name == "Displaced" and b is not None:
        return "Ya" if b == 1 else "Tidak"
    if feature_name == "Daytime_evening_attendance" and b is not None:
        return "Kuliah siang" if b == 1 else "Kuliah malam"
    if feature_name in ("International", "Educational_special_needs") and b is not None:
        return "Ya" if b == 1 else "Tidak"
    if abs(fv - int(fv)) < 1e-6:
        return f"{int(fv)}"
    return f"{fv:.2f}"


COURSE_ID_LABELS = {
    33: "Teknologi Produksi Biofuel",
    171: "Desain Animasi & Multimedia",
    8014: "Pelayanan Sosial (malam)",
    9003: "Agronomi",
    9070: "Desain Komunikasi",
    9085: "Asisten Kedokteran Hewan",
    9119: "Teknik Informatika",
    9130: "Ilmu Kuda (Equiniculture)",
    9147: "Manajemen",
    9238: "Pelayanan Sosial",
    9254: "Pariwisata",
    9500: "Keperawatan",
    9556: "Higiene Mulut",
    9670: "Manajemen Iklan & Pemasaran",
    9773: "Jurnalisme & Komunikasi",
    9853: "Pendidikan Dasar",
    9991: "Manajemen (malam)",
}

MARITAL_ID_LABELS = {
    1: "Belum menikah",
    2: "Menikah",
    3: "Janda / duda",
    4: "Bercerai",
    5: "Kawin belum tercatat (facto union)",
    6: "Pisah harta (legal)",
}


inject_styles()
st.markdown(
    """
    <div class="jj-hero">
        <div class="badge">Jaya Jaya Institut</div>
        <h1>Prediksi risiko dropout siswa</h1>
        <p>Isi data di sisi kiri, lalu klik <strong>Jalankan prediksi</strong> di kanan. Model memperkirakan potensi
        lulus (graduate) atau terindikasi dropout — untuk membantu bimbingan dini di kampus.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col_left, col_right = st.columns([1.15, 0.85])

with col_left:
    st.markdown(
        '<p class="jj-section-label" style="margin:0.5rem 0 0.75rem 0">📋 Formulir data siswa</p>',
        unsafe_allow_html=True,
    )

    section_header("Informasi demografis", "👤")
    c1, c2 = st.columns(2)
    with c1:
        marital_status = st.selectbox("Status perkawinan", [1, 2, 3, 4, 5, 6],
                                       format_func=lambda x: MARITAL_ID_LABELS[x])
        gender = st.selectbox("Jenis kelamin", [0, 1], format_func=lambda x: {0: "Perempuan", 1: "Laki-laki"}[x])
        age_at_enrollment = st.number_input("Usia saat mendaftar (tahun)", min_value=17, max_value=70, value=20)
    with c2:
        displaced = st.selectbox("Pindahan / tergeser (displaced)", [0, 1], format_func=lambda x: {0: "Tidak", 1: "Ya"}[x])
        international = st.selectbox("Mahasiswa internasional", [0, 1], format_func=lambda x: {0: "Tidak", 1: "Ya"}[x])
        nacionality = st.number_input("Kewarganegaraan (kode)", min_value=1, max_value=200, value=1, help="Kode sesuai dataset asli")

    section_header("Informasi pendaftaran", "📝")
    c3, c4 = st.columns(2)
    with c3:
        application_mode = st.number_input("Cara pendaftaran (kode)", min_value=1, max_value=60, value=1)
        application_order = st.number_input("Urutan pilihan program (kode)", min_value=0, max_value=9, value=1)
        _course_ids = [33, 171, 8014, 9003, 9070, 9085, 9119, 9130, 9147, 9238, 9254, 9500, 9556, 9670, 9773, 9853, 9991]
        course = st.selectbox("Program studi", _course_ids, format_func=lambda x: f"{COURSE_ID_LABELS.get(x, str(x))} (kode {x})")
    with c4:
        daytime_evening = st.selectbox("Waktu kuliah", [0, 1], format_func=lambda x: {0: "Malam", 1: "Siang"}[x])
        previous_qualification = st.number_input("Kualifikasi pendidikan sebelumnya (kode)", min_value=1, max_value=50, value=1)
        previous_qualification_grade = st.number_input("Nilai kualifikasi sebelumnya", min_value=0.0, max_value=200.0, value=120.0, step=0.1)

    section_header("Keluarga & keuangan", "👨‍👩‍👧")
    c5, c6 = st.columns(2)
    with c5:
        mothers_qualification = st.number_input("Pendidikan ibu (kode)", min_value=1, max_value=50, value=1)
        fathers_qualification = st.number_input("Pendidikan ayah (kode)", min_value=1, max_value=50, value=1)
        mothers_occupation = st.number_input("Pekerjaan ibu (kode)", min_value=0, max_value=200, value=5)
    with c6:
        fathers_occupation = st.number_input("Pekerjaan ayah (kode)", min_value=0, max_value=200, value=5)
        admission_grade = st.number_input("Nilai penerimaan (admission grade)", min_value=0.0, max_value=200.0, value=127.0, step=0.1)
        educational_special_needs = st.selectbox("Kebutuhan pendidikan khusus", [0, 1], format_func=lambda x: {0: "Tidak", 1: "Ya"}[x])

    c7, c8 = st.columns(2)
    with c7:
        debtor = st.selectbox("Status debitur", [0, 1], format_func=lambda x: {0: "Tidak", 1: "Ya"}[x])
        scholarship_holder = st.selectbox("Pemegang beasiswa", [0, 1], format_func=lambda x: {0: "Tidak", 1: "Ya"}[x])
    with c8:
        tuition_fees_up_to_date = st.selectbox("Uang kuliah sudah dibayar sesuai jadwal", [0, 1],
                                                format_func=lambda x: {0: "Belum", 1: "Ya (lunas)"}[x])

    section_header("Performa akademik — semester 1", "📊")
    c9, c10 = st.columns(2)
    with c9:
        cu_1st_credited = st.number_input("SKS / unit kurikuler diakui (sem. 1)", min_value=0, max_value=30, value=0)
        cu_1st_enrolled = st.number_input("Jumlah mata kuliah diambil (sem. 1)", min_value=0, max_value=30, value=6)
        cu_1st_evaluations = st.number_input("Jumlah evaluasi (sem. 1)", min_value=0, max_value=50, value=6)
    with c10:
        cu_1st_approved = st.number_input("Jumlah mata kuliah lulus (sem. 1)", min_value=0, max_value=30, value=5)
        cu_1st_grade = st.number_input("Rata-rata nilai mata kuliah (sem. 1)", min_value=0.0, max_value=20.0, value=12.0, step=0.1)
        cu_1st_without_eval = st.number_input("Mata kuliah tanpa evaluasi (sem. 1)", min_value=0, max_value=20, value=0)

    section_header("Performa akademik — semester 2", "📈")
    c11, c12 = st.columns(2)
    with c11:
        cu_2nd_credited = st.number_input("SKS / unit kurikuler diakui (sem. 2)", min_value=0, max_value=30, value=0)
        cu_2nd_enrolled = st.number_input("Jumlah mata kuliah diambil (sem. 2)", min_value=0, max_value=30, value=6)
        cu_2nd_evaluations = st.number_input("Jumlah evaluasi (sem. 2)", min_value=0, max_value=50, value=6)
    with c12:
        cu_2nd_approved = st.number_input("Jumlah mata kuliah lulus (sem. 2)", min_value=0, max_value=30, value=5)
        cu_2nd_grade = st.number_input("Rata-rata nilai mata kuliah (sem. 2)", min_value=0.0, max_value=20.0, value=12.0, step=0.1)
        cu_2nd_without_eval = st.number_input("Mata kuliah tanpa evaluasi (sem. 2)", min_value=0, max_value=20, value=0)

    section_header("Indikator ekonomi makro", "🌐")
    c13, c14, c15 = st.columns(3)
    with c13:
        unemployment_rate = st.number_input("Tingkat pengangguran (%)", min_value=0.0, max_value=30.0, value=10.8, step=0.1)
    with c14:
        inflation_rate = st.number_input("Tingkat inflasi (%)", min_value=-5.0, max_value=20.0, value=1.4, step=0.1)
    with c15:
        gdp = st.number_input("PDB / GDP (indikator)", min_value=-10.0, max_value=10.0, value=1.74, step=0.01)


base_features = {
    'Marital_status': marital_status,
    'Application_mode': application_mode,
    'Application_order': application_order,
    'Course': course,
    'Daytime_evening_attendance': daytime_evening,
    'Previous_qualification': previous_qualification,
    'Previous_qualification_grade': previous_qualification_grade,
    'Nacionality': nacionality,
    'Mothers_qualification': mothers_qualification,
    'Fathers_qualification': fathers_qualification,
    'Mothers_occupation': mothers_occupation,
    'Fathers_occupation': fathers_occupation,
    'Admission_grade': admission_grade,
    'Displaced': displaced,
    'Educational_special_needs': educational_special_needs,
    'Debtor': debtor,
    'Tuition_fees_up_to_date': tuition_fees_up_to_date,
    'Gender': gender,
    'Scholarship_holder': scholarship_holder,
    'Age_at_enrollment': age_at_enrollment,
    'International': international,
    'Curricular_units_1st_sem_credited': cu_1st_credited,
    'Curricular_units_1st_sem_enrolled': cu_1st_enrolled,
    'Curricular_units_1st_sem_evaluations': cu_1st_evaluations,
    'Curricular_units_1st_sem_approved': cu_1st_approved,
    'Curricular_units_1st_sem_grade': cu_1st_grade,
    'Curricular_units_1st_sem_without_evaluations': cu_1st_without_eval,
    'Curricular_units_2nd_sem_credited': cu_2nd_credited,
    'Curricular_units_2nd_sem_enrolled': cu_2nd_enrolled,
    'Curricular_units_2nd_sem_evaluations': cu_2nd_evaluations,
    'Curricular_units_2nd_sem_approved': cu_2nd_approved,
    'Curricular_units_2nd_sem_grade': cu_2nd_grade,
    'Curricular_units_2nd_sem_without_evaluations': cu_2nd_without_eval,
    'Unemployment_rate': unemployment_rate,
    'Inflation_rate': inflation_rate,
    'GDP': gdp,
}

sem1_ratio = cu_1st_approved / cu_1st_enrolled if cu_1st_enrolled > 0 else 0
sem2_ratio = cu_2nd_approved / cu_2nd_enrolled if cu_2nd_enrolled > 0 else 0
base_features['Sem1_approved_ratio'] = sem1_ratio
base_features['Sem2_approved_ratio'] = sem2_ratio

input_df = pd.DataFrame([base_features])
input_df = input_df[feature_names]

with col_right:
    st.markdown(
        '<p class="jj-section-label" style="margin:0.5rem 0 0.4rem 0">🎯 Hasil prediksi</p>',
        unsafe_allow_html=True,
    )

    if st.button("Jalankan prediksi", type="primary", use_container_width=True):
        input_scaled = scaler.transform(input_df)
        prediction = model.predict(input_scaled)[0]
        probability = model.predict_proba(input_scaled)[0]

        prob_graduate = probability[0] * 100
        prob_dropout = probability[1] * 100

        if prediction == 1:
            st.markdown(
                f"""
                <div class="jj-result bad">
                    <h3>Perlu perhatian — risiko dropout</h3>
                    <p style="margin:0.2rem 0 0.5rem; font-size:0.9rem; opacity:0.9">Model memperkirakan siswa berpotensi mengundurkan diri / tidak menyelesaikan studi.</p>
                    <div class="big">{prob_dropout:.1f}%</div>
                    <p style="margin:0; font-size:0.8rem; opacity:0.85">Peluang terindikasi <strong>dropout</strong></p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div class="jj-result ok">
                    <h3>Prediksi lulus (graduate)</h3>
                    <p style="margin:0.2rem 0 0.5rem; font-size:0.9rem; opacity:0.9">Model memperkirakan siswa cenderung menyelesaikan pendidikan.</p>
                    <div class="big">{prob_graduate:.1f}%</div>
                    <p style="margin:0; font-size:0.8rem; opacity:0.85">Peluang <strong>lulus</strong></p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        p_drop = min(max(prob_dropout / 100.0, 0.0), 1.0)
        st.caption(f"Indikator risiko dropout (skala 0–100%): **{prob_dropout:.1f}%**")
        st.progress(p_drop)

        st.markdown(
            """
            <p class="jj-section-label" style="margin:0.7rem 0 0.4rem 0">📌 Rincian probabilitas</p>
            """,
            unsafe_allow_html=True,
        )
        cga, cda = st.columns(2)
        with cga:
            st.metric("Lulus (graduate)", f"{prob_graduate:.1f}%", delta=None)
        with cda:
            st.metric("Dropout", f"{prob_dropout:.1f}%", delta=None)

        st.markdown(
            """
            <p class="jj-section-label" style="margin:0.6rem 0 0.4rem 0">🔬 Faktor paling memengaruhi (model)</p>
            <p style="font-size:0.8rem; color:#64748b; margin:0 0 0.6rem 0">Lima sinyal terkuat. Persentase = seberapa sering
            feature ini “diperhatikan” model relatif ke semua feature.</p>
            """,
            unsafe_allow_html=True,
        )
        try:
            fi = pd.read_csv('feature_importance.csv')
            top5 = fi.head(5)
            for _, row in top5.iterrows():
                feat_name = row['Feature']
                importance = float(row['Importance'])
                label = FEATURE_LABELS.get(
                    feat_name,
                    feat_name.replace("_", " ").title(),
                )
                raw_val = base_features.get(feat_name, "N/A")
                tampil = user_friendly_value(feat_name, raw_val)
                st.markdown(
                    f"""
                    <div class="jj-factor">
                        <b>{label}</b><br/>
                        <span style="color:#64748b">Isian Anda: <i>{tampil}</i></span><br/>
                        <span style="color:#7c3aed; font-size:0.8rem; font-weight:600">Pengaruh relatif: {importance:.1%}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        except FileNotFoundError:
            st.warning("File `feature_importance.csv` belum ditemukan. Jalankan `notebook.ipynb` dulu.")

    else:
        st.markdown(
            """
            <div class="jj-card" style="text-align:center; padding:1.4rem 1.1rem">
                <p style="font-size:1.3rem; margin:0 0 0.4rem 0">✨</p>
                <p style="color:#0f172a; font-weight:600; margin:0; font-size:0.95rem">Siap dianalisis</p>
                <p style="color:#64748b; font-size:0.86rem; margin:0.5rem 0 0; line-height:1.45">
                    Lengkapi formulir di kiri, lalu tekan <strong style="color:#5b21b6">Jalankan prediksi</strong> untuk
                    probabilitas lulus & dropout beserta sinyal penting.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("---")
st.markdown(
    '<p class="jj-footer">Dani Ramdani — Proyek Akhir Data Science · Jaya Jaya Institut</p>',
    unsafe_allow_html=True,
)
