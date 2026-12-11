from pathlib import Path
import joblib
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Student Dropout Risk Dashboard", page_icon="🎓", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "student_dropout_model.joblib"
ENROLLED_PATH = BASE_DIR / "enrolled_students_for_future_prediction.csv"

st.title("🎓 Student Dropout Risk Dashboard")
st.caption("Dashboard prediktif untuk membantu prioritas pendampingan siswa — Jaya Jaya Institut")
st.info(
    "Model binary: Dropout = 1 dan Graduate = 0. Siswa Enrolled tidak digunakan "
    "untuk training/evaluasi; data ini hanya diprediksi sebagai kandidat status akhir."
)

@st.cache_resource
def load_artifact(path, modified_time):
    return joblib.load(path)

def stop_with_error(message):
    st.error(message)
    st.stop()

if not MODEL_PATH.exists():
    stop_with_error(
        f"File {MODEL_PATH.name} belum ditemukan. Jalankan seluruh notebook revisi "
        "dan simpan file model di folder yang sama dengan aplikasi."
    )
if not ENROLLED_PATH.exists():
    stop_with_error(
        f"File {ENROLLED_PATH.name} belum ditemukan. Jalankan notebook revisi "
        "agar data Enrolled diekspor ke folder aplikasi."
    )

try:
    artifact = load_artifact(str(MODEL_PATH), MODEL_PATH.stat().st_mtime)
    enrolled = pd.read_csv(ENROLLED_PATH)
except Exception as exc:
    stop_with_error(f"Gagal membaca model atau data Enrolled: {exc}")

required_artifact_keys = {"model", "feature_columns"}
if not isinstance(artifact, dict) or not required_artifact_keys.issubset(artifact):
    stop_with_error("Format file model tidak sesuai. Jalankan ulang notebook revisi bagian penyimpanan model.")

model = artifact["model"]
feature_columns = list(artifact["feature_columns"])
model_name = artifact.get("model_name", "Model klasifikasi")
metrics = artifact.get("metrics", {})

enrolled.columns = enrolled.columns.astype(str).str.strip()
if "Status" in enrolled.columns:
    enrolled = enrolled[enrolled["Status"].astype(str).str.strip().eq("Enrolled")].copy()
if enrolled.empty:
    stop_with_error("Data Enrolled kosong atau tidak ditemukan.")

missing = [c for c in feature_columns if c not in enrolled.columns]
if missing:
    stop_with_error("Kolom fitur tidak lengkap: " + ", ".join(missing))

X = enrolled.loc[:, feature_columns].copy()
for col in feature_columns:
    X[col] = pd.to_numeric(X[col], errors="coerce")

# Samakan perlakuan nilai kosong dengan notebook: imputasi median dari data Enrolled
# hanya sebagai penanganan input; fitur model dan urutannya tetap mengikuti artefak.
if X.isna().any().any():
    X = X.fillna(X.median(numeric_only=True))
if X.isna().any().any():
    stop_with_error("Masih ada nilai kosong pada fitur setelah imputasi. Periksa file CSV.")

try:
    prob = model.predict_proba(X)
    classes = list(model.classes_)
    if 1 not in classes:
        stop_with_error("Model tidak memiliki kelas Dropout (label 1). Periksa ulang training.")
    dropout_prob = prob[:, classes.index(1)]
    pred = (dropout_prob >= 0.5).astype(int)
except Exception as exc:
    stop_with_error(f"Prediksi seluruh siswa Enrolled gagal: {exc}")

results = enrolled.copy().reset_index(drop=True)
results.insert(0, "ID_Data_Asal", np.arange(len(results)))
results["Probabilitas_Dropout"] = dropout_prob
results["Probabilitas_Dropout_Persen"] = (dropout_prob * 100).round(2)
results["Prediksi_Status"] = np.where(pred == 1, "Dropout", "Graduate")

# Ambang ini adalah aturan operasional awal, bukan hasil kalibrasi probabilitas.
results["Tingkat_Risiko"] = pd.cut(
    results["Probabilitas_Dropout"],
    bins=[-0.000001, 0.40, 0.70, 1.000001],
    labels=["Rendah", "Sedang", "Tinggi"],
    include_lowest=True
).astype(str)

st.subheader("Ringkasan Model")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Model Final", model_name)
c2.metric("Siswa Enrolled Diprediksi", f"{len(results):,}")
c3.metric("Prediksi Dropout", f"{(results['Prediksi_Status'] == 'Dropout').sum():,}")
c4.metric("Risiko Tinggi", f"{(results['Tingkat_Risiko'] == 'Tinggi').sum():,}")

if metrics:
    with st.expander("Lihat metrik evaluasi model pada data testing"):
        st.json(metrics)

st.caption(
    "Kategori risiko awal: Rendah < 40%, Sedang 40–<70%, Tinggi ≥ 70%. "
    "Ambang ini untuk prioritas peninjauan dan perlu dievaluasi bersama pihak institusi."
)

st.divider()
st.subheader("Daftar Prioritas Pendampingan")

f1, f2 = st.columns([1, 1])
risk_options = ["Semua", "Tinggi", "Sedang", "Rendah"]
selected_risk = f1.selectbox("Filter tingkat risiko", risk_options, index=0)

course_values = sorted(results["Course"].dropna().unique().tolist()) if "Course" in results.columns else []
selected_course = f2.selectbox("Filter kode program studi (Course)", ["Semua"] + [str(v) for v in course_values])

filtered = results.copy()
if selected_risk != "Semua":
    filtered = filtered[filtered["Tingkat_Risiko"] == selected_risk]
if selected_course != "Semua" and "Course" in filtered.columns:
    filtered = filtered[filtered["Course"].astype(str) == selected_course]

display_cols = ["ID_Data_Asal"]
for col in ["Course", "Age_at_enrollment", "Curricular_units_1st_sem_approved",
            "Curricular_units_2nd_sem_approved", "Tuition_fees_up_to_date",
            "Debtor", "Scholarship_holder"]:
    if col in filtered.columns:
        display_cols.append(col)
display_cols += ["Prediksi_Status", "Probabilitas_Dropout_Persen", "Tingkat_Risiko"]

table = filtered[display_cols].sort_values(
    "Probabilitas_Dropout_Persen", ascending=False
)
st.write(f"Menampilkan **{len(table):,}** dari **{len(results):,}** siswa.")
st.dataframe(table, use_container_width=True, hide_index=True)

csv_data = table.to_csv(index=False).encode("utf-8")
st.download_button(
    "Unduh daftar prioritas (CSV)",
    data=csv_data,
    file_name="daftar_prioritas_dropout.csv",
    mime="text/csv"
)

st.divider()
st.subheader("Pola Risiko Berdasarkan Kelompok")

left, right = st.columns(2)
with left:
    risk_counts = results["Tingkat_Risiko"].value_counts().reindex(["Tinggi", "Sedang", "Rendah"]).fillna(0).reset_index()
    risk_counts.columns = ["Tingkat Risiko", "Jumlah Siswa"]
    fig = px.bar(risk_counts, x="Tingkat Risiko", y="Jumlah Siswa",
                 title="Jumlah Siswa per Tingkat Risiko", text="Jumlah Siswa")
    st.plotly_chart(fig, use_container_width=True)

with right:
    if "Course" in results.columns:
        course_summary = (results.groupby("Course", dropna=False)
                          .agg(Jumlah_Siswa=("ID_Data_Asal", "count"),
                               Rata_Rata_Probabilitas_Dropout=("Probabilitas_Dropout_Persen", "mean"))
                          .reset_index()
                          .sort_values("Rata_Rata_Probabilitas_Dropout", ascending=False)
                          .head(15))
        fig2 = px.bar(course_summary, x="Course", y="Rata_Rata_Probabilitas_Dropout",
                      hover_data=["Jumlah_Siswa"],
                      title="15 Kode Course dengan Rata-rata Probabilitas Dropout Tertinggi",
                      labels={"Rata_Rata_Probabilitas_Dropout": "Rata-rata probabilitas Dropout (%)"})
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Kolom Course tidak tersedia pada data.")

st.subheader("Detail Satu Siswa")
chosen_id = st.selectbox("Pilih ID data untuk melihat detail", results["ID_Data_Asal"].tolist())
selected_row = results.loc[results["ID_Data_Asal"] == chosen_id].iloc[0]
d1, d2, d3 = st.columns(3)
d1.metric("Prediksi Status", selected_row["Prediksi_Status"])
d2.metric("Probabilitas Dropout", f"{selected_row['Probabilitas_Dropout_Persen']:.2f}%")
d3.metric("Tingkat Risiko", selected_row["Tingkat_Risiko"])
st.write("Fitur utama siswa:")
detail_features = [c for c in ["Course", "Age_at_enrollment",
    "Curricular_units_1st_sem_approved", "Curricular_units_2nd_sem_approved",
    "Tuition_fees_up_to_date", "Debtor", "Scholarship_holder"] if c in results.columns]
st.dataframe(selected_row[detail_features].to_frame("Nilai"), use_container_width=True)

st.warning(
    "Prediksi adalah estimasi pola historis, bukan kepastian atau keputusan otomatis. "
    "Verifikasi kondisi siswa melalui dosen wali/konselor sebelum menentukan tindak lanjut."
)
st.caption("Jaya Jaya Institut | Student Dropout Risk Dashboard")
