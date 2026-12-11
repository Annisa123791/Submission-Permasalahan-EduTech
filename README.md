# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Jaya Jaya Institut merupakan institusi pendidikan yang menghadapi tantangan dalam mempertahankan siswa agar dapat menyelesaikan pendidikan
hingga lulus. Salah satu permasalahan yang perlu mendapatkan perhatian adalah adanya siswa yang mengalami dropout atau berhenti sebelum
menyelesaikan pendidikannya.

Untuk membantu mengatasi permasalahan tersebut, diperlukan analisis data yang dapat memberikan gambaran mengenai kondisi akademik, demografis,
dan sosial-ekonomi siswa. Melalui pemanfaatan data, institusi diharapkan dapat mengidentifikasi faktor-faktor yang berkaitan dengan risiko
dropout serta menentukan langkah pencegahan yang lebih tepat. Dalam proyek ini dilakukan analisis data, pengembangan model Machine Learning, dan pembuatan dashboard visualisasi untuk membantu Jaya Jaya Institut melakukan pemantauan performa siswa serta mendukung pengambilan keputusan berbasis data.

### Permasalahan Bisnis

1.  Adanya siswa yang mengalami dropout sebelum menyelesaikan pendidikan.
2.  Belum optimalnya pemantauan performa akademik siswa berdasarkan jumlah mata kuliah yang berhasil diselesaikan dan nilai akademik.
3.  Perlunya pemahaman mengenai hubungan kondisi finansial, seperti pembayaran SPP, status debtor, dan kepemilikan beasiswa, terhadap status akademik siswa.
4.  Perlunya identifikasi karakteristik siswa, termasuk usia saat mendaftar, yang berkaitan dengan status kelulusan.
5.  Dibutuhkan sistem pemantauan berbasis visualisasi data agar pihak institusi lebih mudah memahami kondisi siswa.
6.  Diperlukan model Machine Learning yang dapat membantu mengklasifikasikan status siswa menjadi Dropout, Enrolled atau Graduate sebagai salah satu upaya mendukung deteksi dini.

### Cakupan Proyek

1.  **Data Understanding:** Memahami struktur dataset, jumlah data, tipe data, distribusi target, serta memeriksa missing value dan data duplikat.
2.  **Exploratory Data Analysis (EDA):** Melakukan eksplorasi data untuk mengidentifikasi pola dan hubungan antara faktor akademik, finansial, demografis, dan status siswa.
3.  **Data Preparation / Preprocessing:** Melakukan encoding pada variabel target, membagi data menjadi data latih dan data uji, melakukan standardisasi fitur numerik, serta menangani ketidakseimbangan kelas menggunakan SMOTE.
4.  **Machine Learning Modeling:** Membangun dan membandingkan dua algoritma klasifikasi, yaitu Logistic Regression dan Random Forest.
5.  **Model Evaluation:** Mengevaluasi performa model menggunakan accuracy, precision, recall, F1-score, dan confusion matrix.
6.  **Business Dashboard:** Membuat dashboard monitoring performa siswa menggunakan Looker Studio dan mengimplementasikan dashboard interaktif menggunakan Streamlit.
7.  **Business Recommendation:** Menyusun rekomendasi tindakan berdasarkan hasil analisis dan pemodelan untuk membantu institusi melakukan pencegahan dropout.

### Persiapan

**Sumber data** :
- [Students' Performance data](https://github.com/dicodingacademy/dicoding_dataset/tree/main/students_performance 'Dicoding GitHub - Students Performance data')
- [Predict Students' Dropout and Academic Success](https://doi.org/10.24432/C5MC89 'UCI Machine Learning - Predict Students Dropout and Academic Success')

Dataset berisi 4.424 baris data dan 37 kolom yang mencakup informasi demografis, sosial-ekonomi, serta performa akademik siswa hingga semester kedua.

Variabel target yang digunakan adalah `Status`, dengan tiga kategori:

-   `Graduate`: Siswa yang telah menyelesaikan pendidikan.
-   `Dropout`: Siswa yang berhenti sebelum menyelesaikan pendidikan.
-   `Enrolled`: Siswa yang masih terdaftar atau menjalani pendidikan.

Berdasarkan hasil pemeriksaan data pada notebook, dataset tidak memiliki missing value maupun data duplikat.

Proyek ini dikembangkan menggunakan Python dan beberapa library untuk analisis data, visualisasi, serta Machine Learning, antara lain:

-   pandas
-   numpy
-   matplotlib
-   seaborn
-   scikit-learn
-   imbalanced-learn
-   streamlit
-   plotly

Instalasi library dapat dilakukan menggunakan perintah berikut:

**Setup environment:**

1. Clone this Repository
   ```bash
   git clone https://github.com/Annisa123791/Submission-Permasalahan-EduTech.git
   ```

2. Create Python Virtual Environment
   ```bash
   python -m venv venv
   ```

2. Activate the Environment
   ```bash
   venv\Scripts\activate
   ```
   alternatif :
   ```source venv/Scripts/activate```

4. Install All the Requirements Inside "requirements.txt"
   ```bash
   pip install -r requirements.txt
   ```

5. Install "plotly"
``` bash
pip install streamlit pandas numpy plotly
```

**Menjalankan Notebook**

1.  Pastikan Python dan Jupyter Notebook atau Google Colab sudah tersedia.
2.  Buka file
    `Submission_Menyelesaikan_Permasalahan_Institusi_Pendidikan_Annisa_Saninah.ipynb`.
3.  Jalankan setiap cell secara berurutan mulai dari tahap persiapan hingga evaluasi model.
4.  Dataset akan dimuat langsung dari URL sumber menggunakan pandas.

**Menjalankan Dashboard Streamlit**

Pastikan file `streamlit_app.py` dan `data.csv` berada dalam satu folder proyek.

Instal library yang dibutuhkan:

``` bash
python -m pip install streamlit pandas plotly
```

Jalankan aplikasi menggunakan perintah:

``` bash
python -m streamlit run streamlit_app.py
```
alternatif :
```streamlit run streamlit_app.py```

And to stop the streamlit application program by ```ctrl + c```

Setelah aplikasi berhasil dijalankan, dashboard dapat diakses melalui alamat lokal yang ditampilkan pada terminal Streamlit.

## Business Dashboard

Business Dashboard dibuat untuk membantu Jaya Jaya Institut memantau dan memahami performa siswa berdasarkan beberapa indikator akademik, finansial, demografis, dan program studi. Dalam proyek ini, dashboard dikembangkan menggunakan dua platform, yaitu Looker Studio dan Streamlit.

**1. Dashboard Looker Studio**

Dashboard Looker Studio menyajikan enam visualisasi utama:

1.  **Distribusi Status Siswa:** Menampilkan proporsi siswa berdasarkan status Graduate, Dropout, dan Enrolled. Hasil visualisasi menunjukkan Graduate sebesar 49,9%, Dropout sebesar 32,1%, dan Enrolled sebesar 17,9%.
2.  **Status Siswa Berdasarkan Status Beasiswa:** Membandingkan jumlah siswa penerima dan bukan penerima beasiswa berdasarkan status akademik.
3.  **Status Siswa Berdasarkan Status Pembayaran SPP:** Menampilkan distribusi siswa berdasarkan kondisi pembayaran biaya pendidikan pada setiap status akademik.
4.  **Rata-Rata Mata Kuliah Disetujui Per Status:** Membandingkan rata-rata jumlah mata kuliah yang disetujui pada semester pertama dan kedua untuk setiap status siswa.
5.  **Rata-Rata Usia Mendaftar Per Status:** Menampilkan perbandingan rata-rata usia siswa saat mendaftar berdasarkan status akademik.
6.  **Jumlah Siswa Per Program Studi:** Menampilkan jumlah siswa pada setiap program studi untuk mengetahui distribusi siswa berdasarkan program yang diambil.

Dashboard ini membantu pihak institusi memperoleh gambaran umum mengenai kondisi siswa dan mengidentifikasi aspek yang perlu mendapatkan perhatian lebih lanjut.

**Link dashboard looker studio:** [Buka Jaya Jaya Institut Student Dashboard](https://datastudio.google.com/reporting/48ec1c2b-069c-4b8e-93e6-38cc8f0aad581')

**2. Dashboard Streamlit**

Selain menggunakan Looker Studio, dashboard juga diimplementasikan menggunakan Streamlit berbasis Python. Dashboard Streamlit mempertahankan enam visualisasi utama yang sama dengan dashboard Looker Studio, sehingga informasi yang disajikan tetap konsisten.

Beberapa fitur yang tersedia pada dashboard Streamlit meliputi:

-   **Visualisasi Distribusi Status Siswa:** Menampilkan perbandingan jumlah dan proporsi siswa berdasarkan status akademik.
-   **Filter Interaktif:** Memungkinkan pengguna menyaring data berdasarkan status siswa, status beasiswa, dan status pembayaran SPP.
-   **Visualisasi Performa Akademik:** Menampilkan rata-rata mata kuliah yang disetujui berdasarkan status siswa.
-   **Visualisasi Karakteristik Siswa:** Menampilkan rata-rata usia pendaftaran berdasarkan status akademik.
-   **Visualisasi Program Studi:** Menampilkan jumlah siswa berdasarkan masing-masing program studi.
-   **Tabel Data:** Memungkinkan pengguna melihat informasi data secara lebih detail.
-   **Download Data:** Menyediakan fitur untuk mengunduh data dalam format CSV.

Dengan adanya dashboard Streamlit, pengguna dapat melakukan eksplorasi data secara lebih interaktif serta memperoleh informasi sesuai kebutuhan
analisis. Dapat diakses secara langsung yang sudah di-deploy ke Streamlit Cloud melalui tautan [berikut ini](https://submission-permasalahan-edutech.streamlit.app/).

## Menjalankan Sistem Machine Learning

Sistem Machine Learning dikembangkan untuk membantu mengklasifikasikan status siswa berdasarkan karakteristik akademik, demografis, dan sosial-ekonomi. Pada proyek ini digunakan dua algoritma klasifikasi sebagai pembanding:

1.  **Logistic Regression:** Digunakan sebagai model baseline untuk melakukan klasifikasi status siswa.
2.  **Random Forest Classifier:** Digunakan sebagai model ensemble untuk menangkap pola hubungan yang lebih kompleks antarfitur.

Tahapan pengembangan model meliputi:

1.  Memisahkan fitur dan target menggunakan variabel `Status`.
2.  Melakukan encoding pada variabel target menggunakan LabelEncoder.
3.  Membagi dataset menjadi data latih dan data uji menggunakan `train_test_split` dengan proporsi 80:20.
4.  Melakukan standardisasi fitur menggunakan StandardScaler.
5.  Menangani ketidakseimbangan kelas pada data latih menggunakan SMOTE.
6.  Melatih model Logistic Regression dan Random Forest.
7.  Melakukan evaluasi menggunakan classification report dan confusion matrix.
8.  Menganalisis feature importance untuk mengetahui fitur yang paling berpengaruh terhadap prediksi status siswa.

**Hasil Evaluasi Model**

Berdasarkan hasil evaluasi pada notebook, Random Forest memperoleh akurasi sebesar 77% dan dipilih sebagai model final.

Hasil evaluasi model:

-   **Accuracy:** 77%
-   **F1-score Dropout:** 0,77
-   **F1-score Enrolled:** 0,52
-   **F1-score Graduate:** 0,86

Hasil tersebut menunjukkan bahwa model memiliki kemampuan yang cukup baik dalam mengklasifikasikan status Dropout dan Graduate. Sementara itu, kelas Enrolled masih menjadi kelas yang paling sulit diprediksi. Berdasarkan analisis feature importance, faktor akademik seperti jumlah mata kuliah yang disetujui dan nilai akademik pada semester pertama dan kedua menjadi fitur yang paling berpengaruh dalam model.

**Cara Menjalankan Prototype Machine Learning**

Prototype Machine Learning tersedia dalam bentuk Jupyter Notebook.

1.  Buka file
    `Submission_Menyelesaikan_Permasalahan_Institusi_Pendidikan_Annisa_Saninah.ipynb` menggunakan Google Colab atau Jupyter Notebook.
2.  Pastikan seluruh library yang dibutuhkan sudah terinstal.
3.  Jalankan setiap cell secara berurutan mulai dari proses pemuatan data, preprocessing, modeling, hingga evaluasi.
4.  Amati hasil evaluasi model dan visualisasi feature importance pada bagian akhir notebook.

**Link prototype machine learning:** [Buka ini](https://colab.research.google.com/drive/1EVQHtHneyM_hcMGf6E8IrAL-X1kSWchn?usp=sharing)

Catatan: Model Machine Learning pada proyek ini dijalankan melalui notebook. Belum terdapat aplikasi prediksi individual berbasis web yang terhubung langsung dengan model tersebut.

## Conclusion

Berdasarkan hasil analisis dan pemodelan yang telah dilakukan, dapat disimpulkan bahwa performa akademik, kondisi finansial, dan karakteristik demografis merupakan aspek penting yang perlu diperhatikan dalam upaya memahami risiko dropout siswa di Jaya Jaya Institut.

1. Hasil Exploratory Data Analysis menunjukkan bahwa jumlah mata kuliah yang disetujui dan nilai akademik pada semester pertama dan kedua memiliki hubungan yang kuat dengan status siswa. Selain itu, faktor finansial seperti keterlambatan pembayaran SPP dan status debtor juga berkaitan dengan kerentanan dropout. Sementara itu, kepemilikan beasiswa menunjukkan peran yang bersifat protektif.
2. Dari proses pemodelan, algoritma Random Forest memperoleh akurasi sebesar 77% dan dipilih sebagai model final karena memberikan performa yang lebih baik dibandingkan Logistic Regression.
3. Dashboard yang dikembangkan menggunakan Looker Studio dan Streamlit memberikan kemudahan dalam memantau distribusi status siswa, performa akademik, kondisi finansial, usia pendaftaran, dan jumlah siswa berdasarkan program studi.

Dengan demikian, hasil proyek ini dapat menjadi dasar bagi Jaya Jaya Institut untuk melakukan pemantauan siswa secara lebih terstruktur dan mendukung pengambilan keputusan berbasis data dalam upaya mengurangi risiko dropout.

> [!NOTE]
> Video singkat penjelasan business dashboard dan kesimpulannya dapat dilihat pada tautan [YouTube](https://youtu.be/Lg7VaNv1Y9o).

### Rekomendasi Action Items

1.  **Terapkan Early Warning Semester 1:** Melakukan pemantauan jumlah mata kuliah yang berhasil diselesaikan pada semester pertama dan memprioritaskan bimbingan akademik bagi siswa dengan capaian rendah.
2.  **Sediakan Solusi Tunggakan SPP:** Memberikan opsi cicilan, keringanan biaya, serta pendampingan finansial bagi siswa yang mengalami kendala pembayaran.
3.  **Perluas Kriteria Beasiswa:** Meningkatkan cakupan beasiswa bagi siswa yang memiliki potensi akademik tetapi menghadapi keterbatasan ekonomi.
4.  **Dukung Mahasiswa Usia Lebih Tua:** Menyediakan program orientasi khusus atau fleksibilitas jadwal yang sesuai dengan kebutuhan mahasiswa non-tradisional.
5.  **Gunakan Dashboard Secara Berkala:** Melakukan pemantauan performa siswa setiap semester melalui dashboard agar institusi dapat mengidentifikasi permasalahan dan melakukan intervensi lebih awal.
6.  **Jadikan Model sebagai Alat Bantu:** Memanfaatkan hasil prediksi Random Forest sebagai sinyal awal bagi dosen wali atau konselor untuk melakukan tindak lanjut secara personal, bukan sebagai dasar pengambilan keputusan otomatis.
