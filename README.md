# Proyek Akhir: Menyelesaikan Permasalahan Institusi Pendidikan
## Studi Kasus: Jaya Jaya Institut

## Business Understanding

Jaya Jaya Institut perlu mengurangi risiko siswa berhenti sebelum menyelesaikan pendidikan. Proyek ini menggabungkan analisis data, dashboard monitoring, dan model Machine Learning untuk membantu institusi memahami karakteristik siswa serta menentukan prioritas pendampingan.

### Permasalahan Bisnis
1. Proporsi siswa Dropout cukup besar dan perlu dipantau.
2. Institusi membutuhkan pemantauan indikator akademik dan finansial.
3. Dibutuhkan identifikasi siswa Enrolled yang perlu ditinjau lebih lanjut.
4. Hasil analisis perlu diterjemahkan menjadi tindakan yang dapat dievaluasi.

### Cakupan Proyek
1. Data Understanding dan pemeriksaan kualitas data.
2. Exploratory Data Analysis (EDA).
3. Data Preparation dan pemisahan siswa Enrolled.
4. Perbandingan Logistic Regression dan Random Forest.
5. Evaluasi model menggunakan data testing.
6. Dashboard monitoring dan dashboard prediktif.
7. Rekomendasi tindakan untuk pendampingan siswa.

## Persiapan

### Sumber Data
Dataset berasal dari dataset Student Performance yang disediakan untuk proyek Dicoding:
https://raw.githubusercontent.com/dicodingacademy/dicoding_dataset/main/students_performance/data.csv

Dataset memiliki 4.424 baris dan 37 kolom. Status terdiri dari Graduate, Dropout, dan Enrolled. Status Enrolled belum memiliki label akhir sehingga tidak digunakan pada training atau evaluasi.

### Setup Environment

1. Clone this Repository
   ```bash
   git clone https://github.com/Annisa123791/Submission-Permasalahan-EduTech.git
   ```

2. Create Python Virtual Environment
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```

3. Install "plotly"
   ``` bash
   pip install streamlit pandas numpy plotly
    ```

4. Install All the Requirements Inside "requirements.txt"
   ```bash
   pip install -r requirements.txt
   ```

5. Jalankan Streamlit
   ```bash
    streamlit run streamlit_edu_app.py
    ```

## Data Preparation dan Modeling

Target binary:
- Dropout = 1
- Graduate = 0

Data Dropout dan Graduate digunakan untuk training/evaluasi. Data Enrolled dipisahkan sebagai kandidat prediksi. Data berlabel dibagi menjadi training dan testing dengan rasio 80:20 serta stratifikasi. StandardScaler digunakan dalam pipeline Logistic Regression dan SMOTE hanya diterapkan pada data training.

Dua algoritma dibandingkan:
- Logistic Regression
- Random Forest

Pemilihan model berdasarkan mean F1-score kelas Dropout melalui Stratified 5-Fold Cross Validation. Berdasarkan output notebook revisi, Logistic Regression terpilih dengan mean F1-score 0,8704, sedangkan Random Forest memperoleh 0,8680. Dengan demikian, **Logistic Regression adalah satu-satunya model final** pada laporan dan aplikasi.

## Evaluation

Evaluasi dilakukan pada holdout test set yang tidak digunakan dalam proses training. 
- Accuracy: 92,42%
- Precision Dropout: 87,79%
- Recall Dropout: 93,66%
- F1-score Dropout: 90,63%
- ROC-AUC: 97,31%

Metrik tersebut merupakan hasil evaluasi holdout. Untuk deployment, pipeline Logistic Regression terpilih kemudian di-fit ulang menggunakan seluruh data berlabel. Metrik evaluasi tetap berasal dari holdout, bukan dihitung ulang pada data training penuh.

## Business Dashboard

### 1. Dashboard Monitoring
Dashboard monitoring awal menyajikan:
1. Distribusi Status Siswa.
2. Rata-rata mata kuliah yang disetujui per status.
3. Status siswa berdasarkan beasiswa.
4. Status siswa berdasarkan pembayaran SPP.
5. Rata-rata usia pendaftaran per status.
6. Jumlah siswa berdasarkan kode program studi (Course).

Link Dashboard Looker Studio: **https://datastudio.google.com/reporting/48ec1c2b-069c-4b8e-93e6-38cc8f0aad58**

Pada visualisasi distribusi status, terlihat 49,9% Graduate, 32,1% Dropout, dan 17,9% Enrolled. Temuan ini merupakan gambaran populasi, bukan probabilitas risiko individual.

### 2. Dashboard Prediktif Streamlit
Aplikasi `streamlit_edu_app.py` menggunakan model Logistic Regression final untuk memprediksi seluruh data Enrolled. Fitur dashboard:
- KPI jumlah siswa Enrolled, prediksi Dropout, dan kategori risiko.
- Probabilitas Dropout setiap siswa.
- Filter tingkat risiko (Rendah, Sedang, Tinggi).
- Filter berdasarkan kode Course.
- Tabel prioritas pendampingan yang diurutkan berdasarkan probabilitas.
- Ringkasan jumlah siswa per tingkat risiko.
- Rata-rata probabilitas per kode Course.
- Detail satu siswa dan unduhan CSV.

Ambang risiko operasional awal:
- Rendah: probabilitas < 40%
- Sedang: 40% sampai < 70%
- Tinggi: ≥ 70%

Ambang tersebut adalah aturan prioritas awal, bukan batas statistik yang telah dikalibrasi. Institusi perlu meninjau dan menyesuaikannya berdasarkan kapasitas pendampingan serta hasil evaluasi pada data historis.

## Conclusion

Proyek ini menghasilkan proses analisis data dan model klasifikasi biner untuk membantu identifikasi awal risiko Dropout. Logistic Regression dipilih berdasarkan mean F1-score kelas Dropout pada cross-validation dan memperoleh Accuracy 92,42% serta Recall Dropout 93,66% pada holdout test. Model diterapkan pada data Enrolled melalui dashboard Streamlit agar institusi dapat melihat probabilitas, menyaring tingkat risiko, dan menyusun prioritas pendampingan. Prediksi merupakan estimasi berdasarkan pola historis.

> [!NOTE]
> Video singkat penjelasan business dashboard dan kesimpulannya dapat dilihat pada tautan [YouTube](https://youtu.be/punB-gVPaWg).

## Rekomendasi Action Items

1. **Tinjau siswa berisiko tinggi setiap bulan.** Gunakan daftar prioritas pada dashboard, catat jumlah siswa yang dihubungi, berhasil ditemui, dan menerima pendampingan.
2. **Pantau capaian akademik setiap semester.** Gunakan jumlah mata kuliah yang disetujui pada semester pertama dan kedua. Tetapkan target peningkatan setelah baseline per status dihitung dari tabel analisis kuantitatif notebook.
3. **Lakukan asesmen kendala finansial.** Tinjau status pembayaran SPP dan debtor secara individual. Tentukan skala bantuan setelah jumlah serta proporsi siswa terdampak dihitung dari tabel analisis finansial notebook.
4. **Tinjau program studi berdasarkan data.** Gunakan tabel tingkat Dropout per kode Course dengan jumlah observasi memadai. Diskusikan hasilnya dengan pengelola program sebelum menetapkan intervensi.
5. **Perbarui dashboard secara berkala.** Jalankan prediksi setiap bulan atau ketika data akademik terbaru tersedia. Evaluasi pelaksanaan melalui jumlah siswa ditinjau, jumlah asesmen, dan tindak lanjut.
6. **Evaluasi model setiap akhir semester.** Setelah status akhir siswa tersedia, hitung ulang Precision, Recall, F1-score, dan confusion matrix. Perbarui model hanya setelah proses validasi dilakukan.


