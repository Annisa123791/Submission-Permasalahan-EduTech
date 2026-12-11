# Proyek Akhir: Menyelesaikan Permasalahan Institusi Pendidikan

**Studi Kasus: Jaya Jaya Institut**  
**Nama:** Annisa Saninah

## Business Understanding

Jaya Jaya Institut menghadapi tantangan dalam mempertahankan siswa agar dapat menyelesaikan pendidikan hingga lulus. Salah satu permasalahan yang perlu mendapatkan perhatian adalah siswa yang mengalami dropout sebelum menyelesaikan pendidikan.

Proyek ini memanfaatkan analisis data, dashboard, dan Machine Learning untuk membantu institusi memahami kondisi siswa serta mengidentifikasi siswa yang berpotensi mengalami dropout.

### Permasalahan Bisnis

1. Adanya siswa yang mengalami dropout sebelum menyelesaikan pendidikan.
2. Belum optimalnya pemantauan performa akademik siswa.
3. Perlunya pemahaman hubungan kondisi finansial, seperti pembayaran SPP, status debtor, dan kepemilikan beasiswa, terhadap status akademik.
4. Perlunya identifikasi karakteristik siswa yang berkaitan dengan status kelulusan.
5. Dibutuhkan dashboard visual untuk memantau kondisi siswa.
6. Diperlukan model Machine Learning untuk membantu mengidentifikasi potensi Dropout atau Graduate.

### Cakupan Proyek

1. **Data Understanding:** memahami struktur dataset, tipe data, distribusi status, missing value, dan duplikasi.
2. **EDA:** mengeksplorasi pola akademik, finansial, demografis, dan status siswa.
3. **Data Preparation:** memisahkan data berlabel Dropout dan Graduate dari data Enrolled, membuat target binary, membagi data latih dan uji, standardisasi, serta menangani ketidakseimbangan kelas dengan SMOTE.
4. **Machine Learning Modeling:** membandingkan Logistic Regression dan Random Forest.
5. **Evaluation:** mengevaluasi model dengan accuracy, precision, recall, F1-score, dan confusion matrix.
6. **Dashboard:** menyediakan dashboard monitoring menggunakan Looker Studio dan Streamlit.
7. **Prototype:** menyediakan aplikasi prediksi status siswa menggunakan Streamlit.

## Persiapan Proyek

### Sumber Data

Dataset berasal dari Dicoding Academy:

<https://raw.githubusercontent.com/dicodingacademy/dicoding_dataset/main/students_performance/data.csv>

Dataset terdiri dari **4.424 baris dan 37 kolom** yang mencakup informasi demografis, sosial-ekonomi, dan performa akademik siswa hingga semester kedua.

Kolom target sumber adalah `Status`, dengan tiga kategori:

- `Graduate`: siswa yang telah menyelesaikan pendidikan.
- `Dropout`: siswa yang berhenti sebelum menyelesaikan pendidikan.
- `Enrolled`: siswa yang masih terdaftar atau menjalani pendidikan.

Berdasarkan pemeriksaan dataset, tidak ditemukan missing value maupun data duplikat.

### Setup Environment

Disarankan menggunakan Python 3.11 agar kompatibilitas library lebih terjaga. Pastikan file `requirements.txt` tersedia di direktori utama proyek.

**Setup Environment - Anaconda**

```bash
conda create --name main-ds python=3.11
conda activate main-ds
pip install -r requirements.txt
```

**Setup Environment - Shell/Terminal**

```bash
pip install pipenv
pipenv install
pipenv shell
pip install -r requirements.txt
```

Alternatif jika tidak menggunakan Pipenv:

```bash
python -m venv .venv
```

Aktivasi environment:

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Kemudian instal dependensi:

```bash
python -m pip install -r requirements.txt
```

### Menjalankan Notebook

1. Buka `Submission_Revisi_Menyelesaikan_Permasalahan_Institusi_Pendidikan.ipynb` menggunakan Google Colab atau Jupyter Notebook.
2. Pastikan dependensi sudah terinstal.
3. Jalankan seluruh cell secara berurutan.
4. Notebook memuat dataset dari URL sumber Dicoding.
5. Pada bagian akhir, notebook melatih ulang model final dan menyimpan file `student_dropout_model.pkl`.

Jika menjalankan notebook di Google Colab, unduh file `student_dropout_model.pkl` dari panel Files setelah cell penyimpanan model berhasil dijalankan.

## Data Preparation dan Machine Learning

### Pemisahan Data Berdasarkan Status

Untuk pemodelan, data dipisahkan menjadi dua kelompok:

- **Data berlabel:** hanya siswa dengan status `Dropout` dan `Graduate` yang digunakan untuk training dan evaluasi.
- **Data Enrolled:** siswa dengan status `Enrolled` dipisahkan dan tidak disertakan dalam training maupun evaluasi karena belum memiliki label akhir.

Target binary ditetapkan sebagai berikut:

| Status | Nilai Target |
|---|---:|
| Dropout | 1 |
| Graduate | 0 |

Jumlah data berdasarkan dataset sumber:

| Kelompok | Jumlah |
|---|---:|
| Dropout | 1.421 |
| Graduate | 2.209 |
| Enrolled (dipisahkan) | 794 |
| Total | 4.424 |

### Tahapan Pemodelan

1. Memisahkan data Dropout dan Graduate dari data Enrolled.
2. Membuat target binary dengan Dropout = 1 dan Graduate = 0.
3. Membagi data berlabel menjadi data latih dan data uji dengan rasio 80:20 serta stratifikasi target.
4. Melakukan standardisasi fitur menggunakan `StandardScaler` di dalam pipeline.
5. Menerapkan SMOTE hanya pada data latih.
6. Melatih dan membandingkan Logistic Regression dan Random Forest.
7. Mengevaluasi model pada data uji yang tidak di-resampling.
8. Memilih Random Forest sebagai model final berdasarkan hasil evaluasi pada eksperimen ini.
9. Melatih ulang pipeline final menggunakan seluruh data berlabel dan menyimpan model untuk digunakan pada prototype.

### Hasil Evaluasi

Dengan random state 42 dan pembagian data 80:20, eksperimen Random Forest menghasilkan akurasi sekitar **93,11%** pada data uji. Rincian metrik dan confusion matrix dapat dilihat pada output notebook yang dijalankan.

Ringkasan metrik Random Forest pada eksperimen tersebut:

| Kelas | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Graduate (0) | 0,94 | 0,94 | 0,94 |
| Dropout (1) | 0,91 | 0,91 | 0,91 |

Nilai evaluasi dapat berbeda jika konfigurasi, versi library, atau pembagian data diubah. Model merupakan alat bantu identifikasi awal, bukan penentu keputusan otomatis.

## Business Dashboard

Dashboard digunakan untuk memantau kondisi siswa dari sisi akademik, finansial, demografis, dan program studi. Dashboard monitoring mempertahankan tiga status sumber, yaitu Dropout, Enrolled, dan Graduate.

### 1. Dashboard Looker Studio

Dashboard menyajikan enam visualisasi utama:

1. Distribusi Status Siswa.
2. Status Siswa Berdasarkan Status Beasiswa.
3. Status Siswa Berdasarkan Status Pembayaran SPP.
4. Rata-Rata Mata Kuliah Disetujui Per Status.
5. Rata-Rata Usia Mendaftar Per Status.
6. Jumlah Siswa Per Program Studi.

Link Dashboard Looker Studio: **[Tambahkan URL Looker Studio yang dapat diakses reviewer]**

Pastikan akses dashboard diatur agar reviewer yang memiliki link dapat melihatnya.

### 2. Dashboard Streamlit

Dashboard Streamlit menampilkan KPI jumlah siswa, distribusi status, visualisasi akademik, beasiswa, pembayaran SPP, usia pendaftaran, dan program studi. Dashboard juga menyediakan filter interaktif, tabel data, serta unduhan CSV.

Jalankan secara lokal:

```bash
python -m streamlit run streamlit_app.py
```

Link Dashboard Streamlit yang telah dipublikasikan:

<https://submission-permasalahan-edutech.streamlit.app/>

## Prototype Machine Learning dengan Streamlit

Prototype Machine Learning disediakan secara terpisah dari dashboard monitoring. Aplikasi memuat model `student_dropout_model.pkl` dan menyediakan dua cara memasukkan data:

1. Memilih data siswa berstatus Enrolled dari `data.csv`.
2. Mengunggah CSV yang memiliki seluruh kolom fitur yang diperlukan model.

Aplikasi menampilkan prediksi status Dropout atau Graduate beserta probabilitas masing-masing kelas.

### File yang Dibutuhkan

Pastikan file berikut berada dalam satu direktori:

```text
project/
├── ml_prototype.py
├── student_dropout_model.pkl
├── data.csv
└── requirements.txt
```

### Menjalankan Prototype Secara Lokal

```bash
python -m streamlit run ml_prototype.py
```

### Deploy ke Streamlit Community Cloud

1. Upload `ml_prototype.py`, `student_dropout_model.pkl`, `data.csv`, dan `requirements.txt` ke repository GitHub.
2. Login ke [Streamlit Community Cloud](https://share.streamlit.io/).
3. Pilih **Create app** dan hubungkan repository GitHub.
4. Pilih branch yang digunakan.
5. Isi **Main file path** dengan `ml_prototype.py`.
6. Klik **Deploy**.
7. Setelah aplikasi berhasil berjalan, salin URL aplikasi dan cantumkan pada bagian berikut.

Link Prototype Machine Learning: **[Tambahkan URL Streamlit Community Cloud setelah deployment berhasil]**

Catatan: file model harus tersedia di repository agar aplikasi dapat memuat model. Jangan mengunggah data pribadi atau data sensitif ke repository publik.

## Conclusion

Proyek ini menghasilkan analisis dan dashboard untuk membantu Jaya Jaya Institut memahami kondisi siswa serta prototype Machine Learning untuk mengidentifikasi potensi Dropout dan Graduate.

Dashboard monitoring tetap menampilkan ketiga status siswa berdasarkan dataset sumber. Sementara itu, pemodelan binary hanya menggunakan siswa berstatus Dropout dan Graduate. Siswa Enrolled dipisahkan karena belum memiliki label akhir dan dapat digunakan sebagai kandidat prediksi pada prototype.

Hasil prediksi perlu diperlakukan sebagai sinyal awal yang harus diverifikasi oleh pihak institusi melalui pendampingan akademik dan evaluasi kondisi siswa.

### Rekomendasi Action Items

1. **Terapkan Early Warning Semester 1:** pantau jumlah mata kuliah yang berhasil diselesaikan dan prioritaskan bimbingan akademik bagi siswa dengan capaian rendah.
2. **Sediakan Solusi Tunggakan SPP:** berikan opsi cicilan, keringanan biaya, dan pendampingan finansial.
3. **Perluas Kriteria Beasiswa:** tingkatkan dukungan bagi siswa yang memiliki potensi akademik tetapi menghadapi keterbatasan ekonomi.
4. **Dukung Siswa dengan Kebutuhan Beragam:** sediakan pendampingan dan fleksibilitas yang sesuai dengan kebutuhan siswa.
5. **Gunakan Dashboard Secara Berkala:** pantau performa siswa setiap semester.
6. **Jadikan Model sebagai Alat Bantu:** gunakan prediksi sebagai sinyal awal bagi dosen wali atau konselor, bukan sebagai dasar keputusan otomatis.
