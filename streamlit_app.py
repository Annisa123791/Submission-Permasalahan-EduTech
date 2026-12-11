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

# 2. SIDEBAR: TOGGLE MODE TERANG & GELAP
st.sidebar.title("🎓 Jaya Jaya Institut")
st.sidebar.caption("Student Performance Monitoring")

dark_mode = st.sidebar.toggle("🌙 Mode Gelap", value=False)
st.sidebar.divider()

# Palet Warna Dinamis Berdasarkan Pilihan Mode
if dark_mode:
    bg_app = "#0E1117"
    bg_sidebar = "#161B22"
    bg_card = "#1E2530"
    border_card = "#2D3748"
    text_primary = "#F1F5F9"
    text_secondary = "#94A3B8"
    header_gradient = "linear-gradient(135deg, #1E293B 0%, #0F172A 100%)"
    plotly_template = "plotly_dark"
    grid_color = "#2D3748"
    axis_color = "#64748B"
    shadow_card = "0 6px 16px rgba(0, 0, 0, 0.35)"
else:
    bg_app = "#F4F7FB"
    bg_sidebar = "#FFFFFF"
    bg_card = "#FFFFFF"
    border_card = "#E2E8F0"
    text_primary = "#183153"
    text_secondary = "#64748B"
    header_gradient = "linear-gradient(135deg, #183153 0%, #274C77 100%)"
    plotly_template = "plotly_white"
    grid_color = "#E2E8F0"
    axis_color = "#CBD5E1"
    shadow_card = "0 4px 12px rgba(15, 23, 42, 0.05)"

# 3. DESAIN DASHBOARD & ANIMASI CSS DINAMIS
st.markdown(f"""
<style>
@keyframes fadeInUp {{
    0% {{
        opacity: 0;
        transform: translateY(16px);
    }}
    100% {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

/* Latar Utama & Header Atas */
.stApp, header[data-testid="stHeader"] {{
    background-color: {bg_app} !important;
    color: {text_primary} !important;
    transition: background-color 0.3s ease, color 0.3s ease;
}}

/* Sidebar Seragam dengan Tema */
section[data-testid="stSidebar"] {{
    background-color: {bg_sidebar} !important;
    border-right: 1px solid {border_card};
    transition: background-color 0.3s ease;
}}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {{
    color: {text_primary} !important;
}}

section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {{
    color: {text_secondary} !important;
}}

/* Teks Area Utama */
section[data-testid="stMain"] h1,
section[data-testid="stMain"] h2,
section[data-testid="stMain"] h3,
section[data-testid="stMain"] p,
section[data-testid="stMain"] label {{
    color: {text_primary} !important;
}}

section[data-testid="stMain"] [data-testid="stCaptionContainer"] p {{
    color: {text_secondary} !important;
}}

/* Banner Header */
.header-box {{
    background: {header_gradient};
    padding: 24px 28px;
    border-radius: 16px;
    border: 1px solid {border_card};
    margin-bottom: 20px;
    box-shadow: {shadow_card};
    animation: fadeInUp 0.5s ease-out;
}}

.main-title {{
    font-size: 28px;
    font-weight: 800;
    color: #FFFFFF !important;
    margin-bottom: 4px;
}}

.subtitle {{
    color: #CBD5E1 !important;
    font-size: 14px;
}}

/* Kartu KPI */
div[data-testid="stMetric"] {{
    background-color: {bg_card} !important;
    padding: 18px 20px;
    border-radius: 14px;
    border: 1px solid {border_card} !important;
    box-shadow: {shadow_card};
    transition: transform 0.25s ease, box-shadow 0.25s ease, background-color 0.3s ease;
    animation: fadeInUp 0.6s ease-out;
}}

div[data-testid="stMetric"]:hover {{
    transform: translateY(-5px);
}}

div[data-testid="stMetricLabel"] *,
div[data-testid="stMetricLabel"] p {{
    color: {text_secondary} !important;
    font-weight: 600 !important;
    font-size: 14px !important;
}}

div[data-testid="stMetricValue"] *,
div[data-testid="stMetricValue"] div {{
    color: {text_primary} !important;
    font-weight: 800 !important;
}}

/* Kotak Chart */
div[data-testid="stVerticalBlockBorderWrapper"] {{
    background-color: {bg_card} !important;
    border-radius: 14px;
    border: 1px solid {border_card} !important;
    box-shadow: {shadow_card};
    padding: 8px;
    transition: transform 0.25s ease, box-shadow 0.25s ease, background-color 0.3s ease;
    animation: fadeInUp 0.7s ease-out;
}}

div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
    transform: translateY(-3px);
}}

/* Expander Data Detail */
div[data-testid="stExpander"] {{
    background-color: {bg_card} !important;
    border-radius: 12px;
    border: 1px solid {border_card} !important;
}}
</style>
""", unsafe_allow_html=True)

# 4. MEMUAT DATASET
@st.cache_data
def load_data():
    data = pd.read_csv("data.csv", sep=";")
    data.columns = data.columns.str.strip()
    return data

try:
    df = load_data()
except FileNotFoundError:
    st.error("File data.csv tidak ditemukan. Pastikan data.csv berada satu folder dengan streamlit_app.py.")
    st.stop()
except Exception as e:
    st.error(f"Gagal membaca dataset: {e}")
    st.stop()

# 5. VALIDASI & PERSIAPAN DATA
required_columns = [
    "Status", "Scholarship_holder", "Tuition_fees_up_to_date",
    "Age_at_enrollment", "Curricular_units_1st_sem_approved",
    "Curricular_units_2nd_sem_approved", "Course"
]

missing_columns = [col for col in required_columns if col not in df.columns]
if missing_columns:
    st.error(f"Kolom tidak ditemukan: {missing_columns}")
    st.stop()

numeric_columns = [
    "Scholarship_holder", "Tuition_fees_up_to_date", "Age_at_enrollment",
    "Curricular_units_1st_sem_approved", "Curricular_units_2nd_sem_approved", "Course"
]
for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["Status"] = df["Status"].astype(str).str.strip()
df = df.dropna(subset=required_columns)

df["Beasiswa"] = df["Scholarship_holder"].map({0: "Tidak", 1: "Ya"})
df["Pembayaran SPP"] = df["Tuition_fees_up_to_date"].map({0: "Belum Lunas", 1: "Lunas"})

status_order = ["Dropout", "Enrolled", "Graduate"]
status_colors = {
    "Dropout": "#F08A5D",
    "Enrolled": "#F6C85F",
    "Graduate": "#36A2A0"
}

# Fungsi Styling Grafik Dinamis Sesuai Mode Terang / Gelap
def style_plotly_chart(fig, height=340):
    fig.update_layout(
        template=plotly_template,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=text_primary, family="sans-serif"),
        height=height,
        margin=dict(t=20, b=20, l=20, r=20),
        transition=dict(duration=500, easing="cubic-in-out")
    )
    fig.update_xaxes(
        showgrid=False,
        linecolor=axis_color,
        tickfont=dict(color=text_secondary),
        title_font=dict(color=text_primary)
    )
    fig.update_yaxes(
        gridcolor=grid_color,
        linecolor=axis_color,
        tickfont=dict(color=text_secondary),
        title_font=dict(color=text_primary)
    )
    return fig

# 6. SIDEBAR FILTER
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
st.markdown("""
<div class="header-box">
    <div class="main-title">🎓 Student Performance Dashboard</div>
    <div class="subtitle">Dashboard Monitoring Performa Siswa & Retensi Akademik — Jaya Jaya Institut</div>
</div>
""", unsafe_allow_html=True)

# 8. KPI SUMMARY
total_students = len(filtered_df)
status_count = filtered_df["Status"].value_counts()

dropout = int(status_count.get("Dropout", 0))
enrolled = int(status_count.get("Enrolled", 0))
graduate = int(status_count.get("Graduate", 0))

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Siswa", f"{total_students:,}")
col2.metric("Graduate", f"{graduate:,}", f"{graduate / total_students * 100:.1f}%")
col3.metric("Dropout", f"{dropout:,}", f"{dropout / total_students * 100:.1f}%", delta_color="inverse")
col4.metric("Enrolled", f"{enrolled:,}", f"{enrolled / total_students * 100:.1f}%", delta_color="off")

st.write("")

# 9 & 10. BARIS CHART 1
col1, col2 = st.columns([1, 1.4])

with col1:
    with st.container(border=True):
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
        fig1.update_traces(textinfo="percent", textposition="inside", textfont_color="#FFFFFF")
        fig1 = style_plotly_chart(fig1, height=330)
        fig1.update_layout(legend_title="", legend=dict(font=dict(color=text_primary)))
        st.plotly_chart(fig1, use_container_width=True)

with col2:
    with st.container(border=True):
        st.subheader("Rata-Rata Mata Kuliah Disetujui")
        approved_df = (
            filtered_df.groupby("Status")[
                ["Curricular_units_1st_sem_approved", "Curricular_units_2nd_sem_approved"]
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
        fig2.update_traces(textposition="outside", textfont_color=text_primary)
        fig2 = style_plotly_chart(fig2, height=330)
        fig2.update_layout(
            legend_title="Semester",
            legend=dict(font=dict(color=text_primary), title_font=dict(color=text_primary)),
            yaxis_title="Rata-rata Mata Kuliah"
        )
        st.plotly_chart(fig2, use_container_width=True)

st.write("")

# 11 & 12. BARIS CHART 2
col3, col4 = st.columns(2)

with col3:
    with st.container(border=True):
        st.subheader("Status Siswa Berdasarkan Beasiswa")
        scholarship_df = (
            filtered_df.groupby(["Status", "Beasiswa"], observed=True)
            .size()
            .reset_index(name="Jumlah")
        )

        fig3 = px.bar(
            scholarship_df,
            x="Status",
            y="Jumlah",
            color="Beasiswa",
            barmode="group",
            text_auto=True,
            category_orders={"Status": status_order},
            color_discrete_map={"Tidak": "#526D9B", "Ya": "#E76F91"}
        )
        fig3.update_traces(textposition="outside", textfont_color=text_primary)
        fig3 = style_plotly_chart(fig3, height=340)
        fig3.update_layout(
            yaxis_title="Jumlah Siswa",
            legend_title="Penerima Beasiswa",
            legend=dict(font=dict(color=text_primary), title_font=dict(color=text_primary))
        )
        st.plotly_chart(fig3, use_container_width=True)

with col4:
    with st.container(border=True):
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
        fig4.update_traces(textposition="outside", textfont_color=text_primary)
        fig4 = style_plotly_chart(fig4, height=340)
        fig4.update_layout(showlegend=False, yaxis_title="Rata-rata Usia (Tahun)")
        st.plotly_chart(fig4, use_container_width=True)

st.write("")

# 13 & 14. BARIS CHART 3
col5, col6 = st.columns(2)

with col5:
    with st.container(border=True):
        st.subheader("Status Siswa Berdasarkan Pembayaran SPP")
        tuition_df = (
            filtered_df.groupby(["Status", "Pembayaran SPP"], observed=True)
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
            color_discrete_map={"Lunas": "#59A96A", "Belum Lunas": "#F2B84B"}
        )
        fig5 = style_plotly_chart(fig5, height=350)
        fig5.update_layout(
            yaxis_title="Jumlah Siswa",
            legend_title="Pembayaran",
            legend=dict(font=dict(color=text_primary), title_font=dict(color=text_primary))
        )
        st.plotly_chart(fig5, use_container_width=True)

with col6:
    with st.container(border=True):
        st.subheader("Jumlah Siswa Per Program Studi (Top 12)")
        course_df = (
            filtered_df.groupby("Course")
            .size()
            .reset_index(name="Jumlah")
            .sort_values("Jumlah", ascending=False)
            .head(12)
            .sort_values("Jumlah", ascending=True)
        )
        course_df["Course"] = "Prodi " + course_df["Course"].astype(int).astype(str)

        fig6 = px.bar(
            course_df,
            x="Jumlah",
            y="Course",
            orientation="h",
            text="Jumlah",
            color="Jumlah",
            color_continuous_scale=["#93C5FD", "#3B82F6"]
        )
        fig6.update_traces(textposition="outside", textfont_color=text_primary)
        fig6 = style_plotly_chart(fig6, height=350)
        fig6.update_layout(
            coloraxis_showscale=False,
            xaxis_title="Jumlah Siswa",
            yaxis_title="Program Studi",
            yaxis=dict(type="category")
        )
        fig6.update_xaxes(showgrid=True, gridcolor=grid_color)
        fig6.update_yaxes(showgrid=False)
        st.plotly_chart(fig6, use_container_width=True)

# 15. DATA DETAIL
st.write("")
with st.expander("📋 Lihat Data Detail Siswa"):
    st.dataframe(filtered_df, use_container_width=True, hide_index=True)
    st.download_button(
        label="⬇️ Download Data Hasil Filter (CSV)",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="student_data_filtered.csv",
        mime="text/csv"
    )

# 16. FOOTER
st.markdown("---")
st.caption("Student Performance Dashboard | Jaya Jaya Institut")
st.caption("Dashboard ini digunakan sebagai alat monitoring dan pendukung pengambilan keputusan berbasis data.")
