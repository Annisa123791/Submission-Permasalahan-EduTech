import streamlit as st
import pandas as pd
import plotly.express as px

# 1. KONFIGURASI HALAMAN

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. DESAIN DASHBOARD

st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
}

.main-title {
    font-size: 28px;
    font-weight: 750;
    color: #183153;
}

.subtitle {
    color: #718096;
    font-size: 14px;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 17px;
    border-radius: 12px;
    border: 1px solid #E5EAF1;
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
}

div[data-testid="stMetricValue"] {
    color: #183153;
}

</style>
""", unsafe_allow_html=True)

# 3. MEMUAT DATASET

@st.cache_data
def load_data():
    data = pd.read_csv("data.csv", sep=";")
    data.columns = data.columns.str.strip()
    return data

try:
    df = load_data()
except FileNotFoundError:
    st.error(
        "File data.csv tidak ditemukan. "
        "Pastikan data.csv berada satu folder dengan streamlit_app.py."
    )
    st.stop()
except Exception as e:
    st.error(f"Gagal membaca dataset: {e}")
    st.stop()

# 4. VALIDASI KOLOM

required_columns = [
    "Status",
    "Scholarship_holder",
    "Tuition_fees_up_to_date",
    "Age_at_enrollment",
    "Curricular_units_1st_sem_approved",
    "Curricular_units_2nd_sem_approved",
    "Course"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Kolom tidak ditemukan: {missing_columns}")
    st.stop()

# 5. PERSIAPAN DATA

numeric_columns = [
    "Scholarship_holder",
    "Tuition_fees_up_to_date",
    "Age_at_enrollment",
    "Curricular_units_1st_sem_approved",
    "Curricular_units_2nd_sem_approved",
    "Course"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Status"] = df["Status"].astype(str).str.strip()

df = df.dropna(subset=required_columns)

df["Beasiswa"] = df["Scholarship_holder"].map({
    0: "Tidak",
    1: "Ya"
})

df["Pembayaran SPP"] = df["Tuition_fees_up_to_date"].map({
    0: "Belum Lunas",
    1: "Lunas"
})

status_order = ["Dropout", "Enrolled", "Graduate"]

status_colors = {
    "Dropout": "#F08A5D",
    "Enrolled": "#F6C85F",
    "Graduate": "#36A2A0"
}

# 6. SIDEBAR FILTER

st.sidebar.title("🎓 Jaya Jaya Institut")
st.sidebar.caption("Student Performance Monitoring")

st.sidebar.divider()

selected_status = st.sidebar.multiselect(
    "Filter Status Siswa",
    options=status_order,
    default=status_order
)

selected_scholarship = st.sidebar.multiselect(
    "Status Beasiswa",
    options=["Ya", "Tidak"],
    default=["Ya", "Tidak"]
)

selected_tuition = st.sidebar.multiselect(
    "Pembayaran SPP",
    options=["Lunas", "Belum Lunas"],
    default=["Lunas", "Belum Lunas"]
)

filtered_df = df[
    df["Status"].isin(selected_status)
    & df["Beasiswa"].isin(selected_scholarship)
    & df["Pembayaran SPP"].isin(selected_tuition)
].copy()

st.sidebar.divider()
st.sidebar.caption("Data Source: Student Performance Dataset")

if filtered_df.empty:
    st.warning("Tidak ada data sesuai filter yang dipilih.")
    st.stop()

# 7. HEADER DASHBOARD

st.markdown(
    '<div class="main-title">Student Performance Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Dashboard Monitoring Performa Siswa - Jaya Jaya Institut'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

# 8. KPI SUMMARY

total_students = len(filtered_df)

status_count = filtered_df["Status"].value_counts()

dropout = int(status_count.get("Dropout", 0))
enrolled = int(status_count.get("Enrolled", 0))
graduate = int(status_count.get("Graduate", 0))

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Siswa",
    f"{total_students:,}"
)

col2.metric(
    "Graduate",
    f"{graduate:,}",
    f"{graduate / total_students * 100:.1f}%"
)

col3.metric(
    "Dropout",
    f"{dropout:,}",
    f"{dropout / total_students * 100:.1f}%"
)

col4.metric(
    "Enrolled",
    f"{enrolled:,}",
    f"{enrolled / total_students * 100:.1f}%"
)

st.divider()

# 9. DISTRIBUSI STATUS SISWA

col1, col2 = st.columns([1, 1.4])

with col1:

    st.subheader("Distribusi Status Siswa")

    status_df = (
        filtered_df["Status"]
        .value_counts()
        .reindex(status_order, fill_value=0)
        .rename_axis("Status")
        .reset_index(name="Jumlah")
    )

    status_df = status_df[status_df["Jumlah"] > 0]

    fig1 = px.pie(
        status_df,
        names="Status",
        values="Jumlah",
        hole=0.60,
        color="Status",
        color_discrete_map=status_colors
    )

    fig1.update_traces(
        textinfo="percent",
        textposition="inside"
    )

    fig1.update_layout(
        height=330,
        margin=dict(t=20, b=20),
        legend_title=""
    )

    st.plotly_chart(fig1, use_container_width=True)

# 10. RATA-RATA MATA KULIAH DISETUJUI

with col2:

    st.subheader("Rata-Rata Mata Kuliah Disetujui")

    approved_df = (
        filtered_df.groupby("Status")[
            [
                "Curricular_units_1st_sem_approved",
                "Curricular_units_2nd_sem_approved"
            ]
        ]
        .mean()
        .reindex(status_order)
        .reset_index()
    )

    approved_df = approved_df.melt(
        id_vars="Status",
        var_name="Semester",
        value_name="Rata-rata"
    )

    approved_df["Semester"] = approved_df["Semester"].map({
        "Curricular_units_1st_sem_approved": "Semester 1",
        "Curricular_units_2nd_sem_approved": "Semester 2"
    })

    fig2 = px.bar(
        approved_df,
        x="Status",
        y="Rata-rata",
        color="Semester",
        barmode="group",
        text_auto=".1f",
        category_orders={"Status": status_order},
        color_discrete_sequence=["#38598B", "#48BFE3"]
    )

    fig2.update_layout(
        height=330,
        margin=dict(t=20, b=20),
        legend_title="Semester",
        yaxis_title="Rata-rata Mata Kuliah"
    )

    st.plotly_chart(fig2, use_container_width=True)

# 11. STATUS BERDASARKAN BEASISWA

col3, col4 = st.columns(2)

with col3:

    st.subheader("Status Siswa Berdasarkan Beasiswa")

    scholarship_df = (
        filtered_df.groupby(
            ["Status", "Beasiswa"],
            observed=True
        )
        .size()
        .reset_index(name="Jumlah")
    )

    fig3 = px.bar(
        scholarship_df,
        x="Status",
        y="Jumlah",
        color="Beasiswa",
        barmode="stack",
        category_orders={"Status": status_order},
        color_discrete_map={
            "Tidak": "#526D9B",
            "Ya": "#E76F91"
        }
    )

    fig3.update_layout(
        height=340,
        margin=dict(t=20, b=20),
        yaxis_title="Jumlah Siswa",
        legend_title="Penerima Beasiswa"
    )

    st.plotly_chart(fig3, use_container_width=True)

# 12. RATA-RATA USIA PENDAFTARAN

with col4:

    st.subheader("Rata-Rata Usia Saat Mendaftar")

    age_df = (
        filtered_df.groupby("Status")["Age_at_enrollment"]
        .mean()
        .reindex(status_order)
        .dropna()
        .reset_index()
    )

    fig4 = px.bar(
        age_df,
        x="Status",
        y="Age_at_enrollment",
        color="Status",
        text_auto=".1f",
        color_discrete_map=status_colors,
        category_orders={"Status": status_order}
    )

    fig4.update_layout(
        height=340,
        margin=dict(t=20, b=20),
        showlegend=False,
        yaxis_title="Rata-rata Usia (Tahun)"
    )

    st.plotly_chart(fig4, use_container_width=True)

# 13. STATUS BERDASARKAN PEMBAYARAN SPP

col5, col6 = st.columns(2)

with col5:

    st.subheader("Status Siswa Berdasarkan Pembayaran SPP")

    tuition_df = (
        filtered_df.groupby(
            ["Status", "Pembayaran SPP"],
            observed=True
        )
        .size()
        .reset_index(name="Jumlah")
    )

    fig5 = px.bar(
        tuition_df,
        x="Status",
        y="Jumlah",
        color="Pembayaran SPP",
        barmode="stack",
        category_orders={"Status": status_order},
        color_discrete_map={
            "Lunas": "#59A96A",
            "Belum Lunas": "#F2B84B"
        }
    )

    fig5.update_layout(
        height=350,
        margin=dict(t=20, b=20),
        yaxis_title="Jumlah Siswa",
        legend_title="Pembayaran"
    )

    st.plotly_chart(fig5, use_container_width=True)

# 14. JUMLAH SISWA PER PROGRAM STUDI

with col6:

    st.subheader("Jumlah Siswa Per Program Studi")

    course_df = (
        filtered_df.groupby("Course")
        .size()
        .reset_index(name="Jumlah")
        .sort_values("Jumlah", ascending=False)
        .head(12)
        .sort_values("Jumlah")
    )

    course_df["Course"] = (
        course_df["Course"].astype(int).astype(str)
    )

    fig6 = px.bar(
        course_df,
        x="Jumlah",
        y="Course",
        orientation="h",
        text="Jumlah",
        color="Jumlah",
        color_continuous_scale=["#A8B8D8", "#344E86"]
    )

    fig6.update_layout(
        height=350,
        margin=dict(t=20, b=20),
        coloraxis_showscale=False,
        xaxis_title="Jumlah Siswa",
        yaxis_title="Kode Program Studi"
    )

    st.plotly_chart(fig6, use_container_width=True)

# 15. DATA DETAIL

st.divider()

with st.expander("Lihat Data Siswa"):

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download Data Hasil Filter",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="student_data_filtered.csv",
        mime="text/csv"
    )

# 16. FOOTER

st.markdown("---")

st.caption(
    "Student Performance Dashboard | Jaya Jaya Institut"
)

st.caption(
    "Dashboard ini digunakan sebagai alat monitoring "
    "dan pendukung pengambilan keputusan berbasis data."
)
