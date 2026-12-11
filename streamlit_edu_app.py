from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Dropout Prediction", page_icon="🎓", layout="wide")

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "student_dropout_model.joblib"
ENROLLED_PATH = BASE_DIR / "enrolled_students_for_future_prediction.csv"

st.title("🎓 Student Dropout Prediction")
st.caption("Prototype klasifikasi risiko status akhir siswa — Jaya Jaya Institut")
st.info(
    "Model binary: Dropout = 1 dan Graduate = 0. Data Enrolled tidak digunakan "
    "untuk training; data tersebut hanya menjadi kandidat prediksi."
)

@st.cache_resource
def load_artifact(path: str, modified_time: float):
    # modified_time menjadi bagian cache key agar model dimuat ulang saat file berubah.
    return joblib.load(path)


def show_error(message: str):
    st.error(message)
    st.stop()

if not MODEL_PATH.is_file():
    show_error(
        f"File model belum ditemukan: {MODEL_PATH.name}. "
        "Jalankan seluruh cell notebook sampai bagian 7, lalu letakkan "
        "student_dropout_model.joblib di folder yang sama dengan streamlit_edu_app.py."
    )

try:
    artifact = load_artifact(str(MODEL_PATH), MODEL_PATH.stat().st_mtime)
except Exception as exc:
    show_error(f"Model gagal dibaca. Pastikan file dibuat dari notebook revisi dan library sesuai. Detail: {exc}")

if not isinstance(artifact, dict) or "model" not in artifact or "feature_columns" not in artifact:
    show_error("Format artefak model tidak sesuai. Jalankan ulang notebook revisi bagian penyimpanan model.")

model = artifact["model"]
feature_columns = list(artifact["feature_columns"])
model_name = artifact.get("model_name", "Model klasifikasi")

with st.expander("Informasi model", expanded=False):
    st.write(f"**Model terpilih:** {model_name}")
    metrics = artifact.get("metrics", {})
    if metrics:
        st.json(metrics)

st.subheader("Pilih data siswa untuk diprediksi")
data_source = st.radio(
    "Sumber data",
    ["Gunakan data Enrolled dari notebook", "Unggah CSV siswa"],
    horizontal=True,
)

input_df = None

if data_source == "Gunakan data Enrolled dari notebook":
    if not ENROLLED_PATH.is_file():
        show_error(
            f"File {ENROLLED_PATH.name} belum ditemukan. Jalankan notebook sampai bagian 7 "
            "dan pastikan file hasil ekspor berada di folder aplikasi."
        )
    try:
        enrolled_df = pd.read_csv(ENROLLED_PATH)
    except Exception as exc:
        show_error(f"Data Enrolled gagal dibaca: {exc}")

    enrolled_df.columns = enrolled_df.columns.astype(str).str.strip()
    if enrolled_df.empty:
        st.warning("Tidak ada data Enrolled pada file hasil ekspor notebook.")
        st.stop()

    # Kolom Status boleh ada pada file Enrolled, tetapi tidak pernah menjadi fitur model.
    if "Status" in enrolled_df.columns:
        enrolled_df = enrolled_df[enrolled_df["Status"].astype(str).str.strip().eq("Enrolled")].copy()
    if enrolled_df.empty:
        st.warning("Tidak ditemukan baris dengan Status = Enrolled.")
        st.stop()

    enrolled_df = enrolled_df.reset_index().rename(columns={"index": "ID_Data_Asal"})
    selected_id = st.selectbox("Pilih ID data siswa Enrolled", enrolled_df["ID_Data_Asal"].tolist())
    input_df = enrolled_df.loc[enrolled_df["ID_Data_Asal"] == selected_id].copy()
else:
    uploaded_file = st.file_uploader("Unggah CSV berisi seluruh fitur siswa", type=["csv"])
    if uploaded_file is None:
        st.info("Silakan unggah file CSV untuk melanjutkan prediksi.")
        st.stop()
    try:
        uploaded_df = pd.read_csv(uploaded_file, sep=None, engine="python")
        uploaded_df.columns = uploaded_df.columns.astype(str).str.strip()
        input_df = uploaded_df.drop(columns=["Status"], errors="ignore").copy()
        st.write("Pratinjau data yang diunggah:")
        st.dataframe(input_df.head(), use_container_width=True)
    except Exception as exc:
        show_error(f"File CSV tidak dapat dibaca: {exc}")

missing_features = [col for col in feature_columns if col not in input_df.columns]
if missing_features:
    show_error("Kolom fitur berikut belum tersedia: " + ", ".join(missing_features))

# Susun fitur dengan urutan persis seperti saat training.
X_input = input_df.loc[:, feature_columns].copy()
for col in feature_columns:
    X_input[col] = pd.to_numeric(X_input[col], errors="coerce")

if X_input.isna().any().any():
    bad_cols = X_input.columns[X_input.isna().any()].tolist()
    show_error("Ada nilai kosong/non-numerik pada fitur: " + ", ".join(bad_cols) + ". Perbaiki CSV sebelum prediksi.")

st.subheader("Data fitur yang akan diprediksi")
st.dataframe(X_input, use_container_width=True)

if st.button("🔍 Prediksi Status Siswa", type="primary"):
    try:
        predictions = model.predict(X_input)
        probabilities = model.predict_proba(X_input) if hasattr(model, "predict_proba") else None
    except Exception as exc:
        show_error(f"Prediksi gagal dijalankan: {exc}")

    result_df = pd.DataFrame({
        "Prediksi Status": ["Dropout" if int(value) == 1 else "Graduate" for value in predictions]
    })

    if probabilities is not None:
        classes = list(model.classes_)
        if 1 in classes:
            result_df["Probabilitas Dropout (%)"] = (probabilities[:, classes.index(1)] * 100).round(2)
        if 0 in classes:
            result_df["Probabilitas Graduate (%)"] = (probabilities[:, classes.index(0)] * 100).round(2)

    st.subheader("Hasil prediksi")
    st.dataframe(result_df, use_container_width=True, hide_index=True)

    dropout_count = int((predictions == 1).sum())
    graduate_count = int((predictions == 0).sum())
    col1, col2 = st.columns(2)
    col1.metric("Prediksi Dropout", dropout_count)
    col2.metric("Prediksi Graduate", graduate_count)

    if len(predictions) == 1:
        if int(predictions[0]) == 1:
            st.error("Model mengindikasikan siswa berpotensi Dropout.")
        else:
            st.success("Model mengindikasikan siswa berpotensi Graduate.")

    st.warning(
        "Hasil prediksi merupakan estimasi berdasarkan pola historis, bukan kepastian "
        "atau keputusan otomatis. Gunakan sebagai sinyal awal untuk verifikasi dan pendampingan."
    )

st.divider()
st.caption("Jaya Jaya Institut | Student Dropout Prediction Prototype")
