# Proyek Akhir: Menyelesaikan Permasalahan Jaya Jaya Institut

## Business Understanding
Jaya Jaya Institut adalah perguruan tinggi yang ingin mengurangi tingkat dropout mahasiswa dengan mengidentifikasi sejak dini mahasiswa yang berpotensi tidak menyelesaikan pendidikan. Dengan deteksi dini, tim pendamping akademik dapat memberikan intervensi tepat waktu sebelum mahasiswa memutuskan untuk berhenti kuliah.

### Permasalahan Bisnis
- Tingkat dropout mahasiswa masih tinggi, yang berdampak pada kelulusan dan reputasi institusi.
- Tidak ada sistem peringatan dini yang berbasis data untuk mengidentifikasi mahasiswa berisiko dropout sejak saat pendaftaran.
- Tim pendamping kesulitan menentukan prioritas mahasiswa mana yang perlu ditinjau lebih lanjut karena keterbatasan data dan sumber daya.

### Cakupan Proyek
- Mengembangkan model machine learning untuk memprediksi status mahasiswa (Dropout, Enrolled, atau Graduate) menggunakan data pada saat pendaftaran.
- Membangun prototype aplikasi Streamlit untuk prediksi individual dan batch melalui CSV.
- Menyediakan business dashboard melalui Metabase untuk memantau tingkat dropout.
- Menyusun rekomendasi action items bagi institusi untuk mengurangi tingkat dropout.

### Persiapan
Sumber data: data.csv
link data: https://raw.githubusercontent.com/dicodingacademy/dicoding_dataset/refs/heads/main/students_performance/data.csv

Setup environment:

1. Pastikan Python terinstal (versi yang digunakan pada proyek ini: **3.14.7**; disarankan Python 3.10 ke atas).
2. Buat dan aktifkan virtual environment (disarankan agar dependensi tidak bentrok):
   ```
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   # atau
   source .venv/bin/activate   # Linux/macOS
   ```
3. Instal dependensi:
   ```
   pip install -r requirements.txt
   ```
4. Pastikan berkas pendukung tersedia bersama `app.py`:
   - `outputs/best_dropout_pipeline.joblib` (model terlatih)
   - `feature_metadata.json` (metadata fitur dan ambang keputusan)
   - `data.csv` (diperlukan jika ingin menjalankan ulang pelatihan di notebook)
5. Jalankan aplikasi:
   ```
   streamlit run app.py
   ```
6. Buka di browser (biasanya `http://localhost:8501`).

Versi Python yang digunakan: **3.14.7**

Pastikan versi Python yang digunakan sesuai untuk menghindari perbedaan perilaku program akibat perbedaan versi interpreter.

## Business Dashboard
Business Dashboard Jaya Jaya Institut dikembangkan untuk memberikan gambaran menyeluruh mengenai kondisi mahasiswa, tingkat dropout, performa akademik, serta faktor-faktor yang berpotensi memengaruhi keberhasilan mahasiswa dalam menyelesaikan pendidikan.

Dashboard ini membantu pihak institusi, khususnya manajemen dan departemen akademik, dalam memantau perkembangan mahasiswa, mengidentifikasi kelompok berisiko, serta menentukan strategi pencegahan dropout berdasarkan data.
A. Key Performance Indicators (KPI)
Dashboard menampilkan enam indikator utama:
- Total Student: Menampilkan jumlah keseluruhan mahasiswa yang terdaftar dalam dataset.
- Dropout: Menampilkan jumlah mahasiswa yang tidak menyelesaikan pendidikan.
- Enrolled: Menampilkan jumlah mahasiswa yang masih menjalani pendidikan.
- Graduate: Menampilkan jumlah mahasiswa yang berhasil menyelesaikan pendidikan.
- Average Age at Enrollment: Menampilkan rata-rata usia mahasiswa ketika pertama kali mendaftar.
- Academic Performance by Status: Membandingkan performa akademik mahasiswa berdasarkan status Dropout, Enrolled, dan Graduate melalui nilai serta pencapaian akademik.
- Dropout Pct: Melihat kelompok mahasiswa yang dropout dalam persentase
- Enrolled Pct: Melihat kelompok mahasiswa yang masih aktif/Enrolled dalam persentase
- Graduate Pct: Melihat kelompok mahasiswa yang lulus/Graduate dalam persentase

B. Analisis Faktor Dropout
Dashboard juga menyediakan beberapa visualisasi untuk mengidentifikasi karakteristik dan faktor yang berkaitan dengan dropout:
1. Dropout by Age: Menganalisis persentase tingkat dropout berdasarkan kelompok usia untuk mengidentifikasi kelompok mahasiswa yang membutuhkan perhatian khusus.
2. Dropout by Attendance: Membandingkan tingkat dropout berdasarkan jenis perkuliahan, yaitu kelas siang dan malam.
3. Financial Status: Menganalisis hubungan antara kondisi finansial mahasiswa, seperti tunggakan pembayaran, status pelunasan biaya pendidikan, dan kepemilikan beasiswa terhadap status akademik.
4. Marital Status: Mengidentifikasi perbedaan status akademik berdasarkan status pernikahan mahasiswa.
5. Dropout by Course: Menampilkan tingkat dropout berdasarkan program studi untuk mengetahui jurusan yang memiliki risiko dropout relatif lebih tinggi.
6. Economic Context by Status: Menganalisis kondisi ekonomi makro, seperti tingkat pengangguran, inflasi, dan GDP berdasarkan status mahasiswa.

## Langkah dan Kredensial Menjalankan METABASE
### Jaya Jaya Insitut – Monitoring Dashboard Dropout Rate
README ini menjelaskan cara menjalankan dashboard Metabase dari file backup `metabase.db.mv.db` menggunakan Docker.
### 1. Persyaratan
Pastikan komputer penerima sudah memiliki:

- Docker Desktop (Windows) atau Docker Engine (Linux/macOS).
- Koneksi internet untuk mengunduh image Metabase dan mengakses database sumber.
- File backup `metabase.db.mv.db` yang disertakan bersama proyek.
- Akses jaringan dan kredensial database Supabase yang diperlukan agar kartu dashboard dapat mengambil data.

### 2. Versi Metabase
**Versi Metabase yang digunakan: `v0.66.1.2`**  
**Docker image: `metabase/metabase:v0.66.1.2`**

Gunakan versi Metabase yang sama dengan versi saat file `metabase.db.mv.db` dibuat. Pada proyek ini, versi yang digunakan adalah **`v0.66.1.2`**. Oleh karena itu, komputer penerima harus menjalankan image `metabase/metabase:v0.66.1.2`. Jangan menggantinya dengan tag `latest` atau versi yang lebih lama ketika memulihkan backup.

Cara memeriksa versi pada komputer pembuat backup:

1. Buka Metabase di browser.
2. Buka menu **Help / About Metabase**.
3. Catat nomor versi yang ditampilkan.
4. Gunakan tag versi yang sama saat menjalankan Docker di komputer penerima.

Perintah `docker inspect metabase --format "{{.Config.Image}}"` hanya menampilkan nama image yang tercatat pada container. Jika hasilnya `metabase/metabase` tanpa tag, perintah tersebut belum memastikan nomor versi aplikasi. Periksa menu **About Metabase** untuk mendapatkan versi yang sebenarnya.

> Versi yang digunakan pada seluruh perintah README ini sudah ditetapkan ke `v0.66.1.2`. Tag image tersebut tersedia pada Docker Hub resmi Metabase.

### 3. Menyiapkan file backup
1. Unduh atau salin file backup ke komputer penerima. Nama file lengkap yang diharapkan adalah `metabase.db.mv.db`.
2. Buat folder untuk menyimpan file tersebut. Contoh Windows:

   ```text
   C:\JayaJayaInstitut\BackupMetabase\
   └── metabase.db.mv.db
   ```

3. Pastikan nama file lengkapnya `metabase.db.mv.db`, bukan `metabase.db.mv` atau `metabase.db.mv.db.mv.db`.

   **Catatan Windows:** File Explorer terkadang menyembunyikan ekstensi file yang dikenal. Jika nama yang terlihat hanya `metabase.db.mv`, aktifkan **File Explorer → View → Show → File name extensions** untuk melihat nama lengkapnya. Kamu juga dapat memeriksanya melalui CMD:

   ```cmd
   dir /b "C:\JayaJayaInstitut\BackupMetabase\metabase.db.mv*"
   ```

   Jika nama file memang benar-benar `metabase.db.mv` (bukan sekadar ekstensi `.db` yang disembunyikan), ubah namanya menjadi `metabase.db.mv.db` sebelum proses restore:

   ```cmd
   ren "C:\JayaJayaInstitut\BackupMetabase\metabase.db.mv" "metabase.db.mv.db"
   ```

### 4. Menjalankan Metabase di Docker
Langkah berikut menggunakan **Windows Command Prompt (CMD)**. Jika menggunakan PowerShell, perintah Docker yang sama dapat dijalankan dengan path file yang sesuai.

#### 4.1 Unduh image Metabase sesuai versi
Gunakan versi `v0.66.1.2` sesuai versi Metabase yang digunakan saat backup dibuat.

```cmd
 docker pull metabase/metabase:v0.66.1.2
```

#### 4.2 Buat container Metabase
Jalankan container menggunakan image versi `v0.66.1.2`:

```cmd
 docker run -d --name metabase -p 3000:3000 metabase/metabase:v0.66.1.2
```

Tunggu hingga proses inisialisasi selesai. Periksa status container:

```cmd
 docker ps -a
```

Periksa log jika diperlukan:

```cmd
 docker logs -f metabase
```

Setelah container berhasil berjalan, hentikan sementara sebelum mengganti database internal dengan file backup.

#### 4.3 Hentikan container
```cmd
 docker stop metabase
```

#### 4.4 Salin file backup ke dalam container
Sesuaikan path sumber jika file disimpan di folder yang berbeda.

```cmd
 docker cp "C:\JayaJayaInstitut\BackupMetabase\metabase.db.mv.db" metabase:/metabase.db/metabase.db.mv.db
```

Perintah tersebut menyalin database backup dari komputer penerima ke lokasi database internal Metabase di dalam container.

#### 4.5 Jalankan kembali container
```cmd
 docker start metabase
```

Periksa log untuk memastikan Metabase berhasil membaca database:

```cmd
 docker logs -f metabase
```

Jangan menyalin atau mengganti file database saat Metabase sedang berjalan. Hentikan container terlebih dahulu agar file H2 tidak sedang digunakan.

### 5. Mengakses dashboard
1. Pastikan container berstatus `Up` dengan perintah:

   ```cmd
   docker ps
   ```

2. Buka browser dan akses:

   ```text
   http://localhost:3000
   ```

3. Login menggunakan akun Metabase yang tersimpan di file backup.
4. Buka Collection tempat dashboard disimpan.
5. Pilih **Jaya Jaya Institut - Monitoring Dashboard Dropout Rate**.

### Kredensial login
Kredensial berikut digunakan apabila akun tersebut memang sudah dibuat pada Metabase sebelum file backup diekspor:

| Keterangan | Nilai |
|---|---|
| Email | `root@mail.com` |
| Password | `root123` |

Jika akun pada file backup masih menggunakan email lain, gunakan kredensial akun yang benar-benar tersimpan pada backup. File backup tidak otomatis mengubah email atau password menjadi nilai contoh di atas.

### 6. Koneksi ke Supabase
File `metabase.db.mv.db` merupakan database internal aplikasi Metabase. File tersebut menyimpan konfigurasi aplikasi, dashboard, pertanyaan, Collection, dan informasi akun; file ini **bukan** salinan dataset di Supabase.

Agar visualisasi menampilkan data, komputer penerima harus dapat terhubung ke internet dan database Supabase yang digunakan proyek. Jika koneksi database tidak tersedia atau kredensial koneksinya tidak valid, dashboard mungkin terbuka tetapi kartu visualisasi dapat gagal memuat data.

Apabila koneksi Supabase gagal, Administrator Metabase perlu memeriksa **Admin settings → Databases**, lalu memastikan host, port, nama database, username, password, dan SSL sesuai dengan konfigurasi Supabase. Jangan memasukkan `anon key` atau `service_role key` sebagai password PostgreSQL.

Jika instalasi sumber menggunakan `MB_ENCRYPTION_SECRET_KEY` untuk mengenkripsi informasi koneksi, kunci yang sama juga diperlukan ketika memulihkan database aplikasi tersebut.

### 7. Pemeriksaan dan pemecahan masalah
| Masalah | Pemeriksaan / solusi |
|---|---|
| `docker run` menyatakan nama container sudah digunakan | Periksa `docker ps -a`. Jika container `metabase` sudah ada, jangan membuat container kedua dengan nama yang sama. Gunakan container tersebut dan lanjutkan dari langkah 4.3. |
| Halaman `localhost:3000` tidak terbuka | Jalankan `docker ps -a` dan `docker logs metabase`. Pastikan container berjalan dan port 3000 tidak digunakan aplikasi lain. |
| Login ditolak | Pastikan email dan password yang digunakan benar-benar tersimpan pada file backup. Kredensial contoh di README hanya berlaku jika sudah disetel sebelum backup dibuat. |
| Dashboard terbuka tetapi grafik gagal memuat data | Periksa koneksi internet, akses Supabase, kredensial PostgreSQL, dan pengaturan SSL pada Metabase. |
| Metabase gagal membaca database | Pastikan nama file di komputer penerima adalah `metabase.db.mv.db`, file tersalin ke `/metabase.db/metabase.db.mv.db`, dan image yang digunakan adalah `metabase/metabase:v0.66.1.2`. Periksa log container. |
| Port 3000 sudah digunakan | Jalankan container dengan pemetaan port lain, misalnya `-p 3001:3000`, lalu buka `http://localhost:3001`. |

### 8. Perintah Docker ringkas
Jika container `metabase` sudah dibuat dan sedang berjalan, proses pemulihan file backup dapat dilakukan dengan urutan berikut di CMD:

```cmd
 docker stop metabase
 docker cp "C:\JayaJayaInstitut\BackupMetabase\metabase.db.mv.db" metabase:/metabase.db/metabase.db.mv.db
 docker start metabase
```

Setelah container aktif, akses `http://localhost:3000` melalui browser.

### 9. Catatan keamanan
- File `metabase.db.mv.db` dapat memuat informasi akun dan konfigurasi koneksi database. Simpan dan bagikan hanya melalui media yang aksesnya dibatasi.
- Ganti password contoh sebelum penggunaan yang terekspos ke internet. `root123` adalah password lemah dan hanya dicantumkan sebagai kredensial demonstrasi apabila memang diwajibkan untuk pengumpulan.
- Jangan mengekspos port Metabase ke internet tanpa HTTPS dan pengaturan keamanan yang sesuai.
- Untuk penggunaan production jangka panjang, pertimbangkan PostgreSQL sebagai application database Metabase dan siapkan backup berkala. H2 lebih sesuai untuk demonstrasi dan penggunaan sederhana.

---

**Nama dashboard:** Jaya Jaya Institut - Monitoring Dahboard Dropout Rate 
**Sumber data:** Supabase PostgreSQL  
**Aplikasi visualisasi:** Metabase `v0.66.1.2`

## Model Machine Learning

### Model Terpilih dan Alasan Pemilihan

Model yang digunakan adalah **Random Forest Classifier**. Pemilihan model ini didasarkan pada evaluasi 5-Fold Stratified Cross-Validation dengan metrik Macro F1-Score, baik sebelum maupun setelah hyperparameter tuning, terhadap dua kandidat model (Random Forest dan Logistic Regression):

| Tahap | Random Forest | Logistic Regression |
|-------|--------------|---------------------|
| Sebelum tuning (Mean CV F1-Macro) | 0,5130 | 0,5662 |
| Setelah tuning (Best CV F1-Macro) | 0,5782 | 0,5728 |

Setelah tuning, Random Forest masih memiliki skor F1-Macro sedikit lebih tinggi (0,5782 vs 0,5728), sehingga dipilih sebagai model terbaik. Model dilatih menggunakan 24 fitur yang tersedia pada saat pendaftaran (enrollment-time features only), tanpa menggunakan nilai performa akademis semester pertama atau kedua.

### Hasil Evaluasi pada Data Uji

Model dievaluasi pada data testing ($N = 885$) dengan hasil berikut:

| Metrik | Nilai |
|--------|-------|
| Accuracy | 0,5808 (58,08%) |
| F1-Score Macro | 0,5430 (54,30%) |
| Precision Dropout | 0,6201 |
| Recall Dropout | 0,6092 |
| Average Precision (AP) Dropout | 0,72 |
| ROC-AUC Dropout (One-vs-Rest) | 0,809 |
| ROC-AUC Enrolled (One-vs-Rest) | 0,695 |
| ROC-AUC Graduate (One-vs-Rest) | 0,787 |
| Precision Enrolled | 0,2939 |
| Recall Enrolled | 0,4214 |
| Precision Graduate | 0,7249 |
| Recall Graduate | 0,6199 |

Performa per kelas pada data uji:
- **Graduate**: F1-Score 0,66 (Recall 61,9%, Precision 72,4%) — performa terbaik.
- **Dropout**: F1-Score 0,61 (Recall 60,9%, Precision 62,0%) — model berhasil menjaring sekitar 59% mahasiswa yang berisiko dropout sejak hari pertama pendaftaran.
- **Enrolled**: F1-Score 0,34 (Recall 42,1%, Precision 29,3%) — kelas paling sulit diklasifikasikan karena karakteristik transisi.

### Cara Model Dipakai untuk Menandai Mahasiswa Berisiko

Model memprediksi salah satu dari tiga outcomes: Dropout, Enrolled, atau Graduate. Mahasiswa yang diprediksi sebagai **Dropout** dengan probabilitas tinggi ditandai sebagai mahasiswa berisiko dan perlu ditinjau lebih lanjut oleh tim pendamping akademik. Probabilitas kelas Dropout digunakan sebagai sinyal awal untuk prioritas intervensi.

#### Ambang keputusan (Decision Threshold)

Prototype menggunakan ambang keputusan kustom pada kelas Dropout:
- **Ambang keputusan Dropout: 0,35** (bukan default 0,50).
- Mahasiswa diprediksi **Dropout** apabila probabilitas kelas Dropout >= 0,35.
- Sebaliknya, prediksi adalah kelas dengan probabilitas tertinggi di antara Enrolled dan Graduate.
- Pada ambang 0,35, metrik kelas Dropout pada data uji: Precision 0,6102, Recall 0,6338.

Pemilihan ambang 0,35 dilakukan melalui analisis trade-off Precision vs Recall pada kelas Dropout menggunakan prediksi validasi silang (out-of-fold) pada data training, untuk menghindari kebocoran data (data leakage). Ambang ini dicatat dalam `feature_metadata.json` dan dibaca oleh aplikasi Streamlit (`app.py`) saat prediksi individual maupun batch.

Model diimplementasikan dalam prototype Streamlit dengan dua mode prediksi:
1. **Prediksi individual**: memasukkan data satu mahasiswa secara manual melalui form.
2. **Prediksi batch (CSV)**: mengunggah file CSV berisi banyak data mahasiswa untuk prediksi sekaligus.

Hasil prediksi menampilkan status prediksi (Dropout/Enrolled/Graduate) beserta probabilitas setiap kelas dan probabilitas dropout.

### Batasan Model

- Hasil prediksi adalah estimasi berdasarkan pola data pelatihan, bukan kepastian.
- Model hanya menggunakan fitur pada saat pendaftaran tanpa informasi performa akademis semester pertama atau kedua.
- Kelas Enrolled memiliki nilai recall yang relatif rendah (0,4214), sehingga sebagian mahasiswa aktif dapat salah diklasifikasikan sebagai Graduate atau Dropout. Ini berpotensi memicu alokasi sumber daya bimbingan ke sasaran yang kurang tepat atau mahasiswa aktif yang mulai kesulitan tidak mendapat perhatian.
- Kode kategori harus mengikuti kode pada dataset/template.
- Model adalah alat bantu *early warning*. Keputusan pendampingan tetap memerlukan verifikasi pihak kampus.
- Model ini tidak boleh digunakan sebagai dasar tunggal untuk menolak layanan atau memberi sanksi kepada mahasiswa.

## Menjalankan Sistem Machine Learning

Prototype sistem machine learning dibangun menggunakan Streamlit dan menggunakan model Random Forest yang telah dilatih di notebook.

Cara menjalankan prototype:
1. Pastikan file model `best_dropout_pipeline.joblib` ada pada folder outputs dan `feature_metadata.json` tersedia dalam folder yang sama dengan `app.py`.
2. Instal dependensi:
   ```
   pip install -r requirements.txt
   ```
3. Jalankan aplikasi:
   ```
   streamlit run app.py
   ```
4. Buka aplikasi di browser (biasanya `http://localhost:8501`).
5. Pilih tab "Prediksi individual" untuk memasukkan data satu mahasiswa secara manual, atau tab "Prediksi CSV" untuk mengunggah banyak data mahasiswa melalui file CSV.
6. Hasil prediksi menampilkan status prediksi (Dropout/Enrolled/Graduate) beserta probabilitas setiap kelas dan probabilitas dropout.

Link untuk mengakses prototype: ....

## Conclusion
Tingginya angka dropout (mencapai 32,12% atau sekitar sepertiga dari total mahasiswa) di Jaya Jaya Institut merupakan tantangan besar yang memerlukan penanganan terarah. Berdasarkan seluruh rangkaian eksplorasi data dan hasil pemodelan prediktif awal (saat pendaftaran), berikut adalah narasi komprehensif mengenai pola utama pemicu dropout serta rekomendasi implementasi sistem deteksi dini (early warning system):

1. Faktor Finansial Sebagai Jangkar Ketahanan Studi
Analisis data menunjukkan bahwa masalah keuangan adalah faktor yang berkaitan erat dengan keputusan mahasiswa untuk berhenti kuliah:
* **Kelancaran Uang Kuliah:** Mahasiswa dengan status pembayaran administrasi kuliah tidak lancar memiliki tingkat dropout sebesar 86,6%. Sebaliknya, kelancaran pembayaran terkait dengan tingkat dropout sebesar 24,7%.
* **Beban Tunggakan & Solusi Beasiswa:** Mahasiswa yang memiliki tunggakan biaya kuliah memiliki tingkat dropout sebesar 62,0% (vs 28,3% pada yang tidak memiliki tunggakan). Di sisi lain, pemberian beasiswa terkait dengan penurunan tingkat dropout hingga hanya 12,2%.
* Insight Permutation Importance mengonfirmasi hal ini dengan menempatkan kepatuhan administrasi (`Tuition_fees_up_to_date`), (`Course`), dan status beasiswa (`Scholarship_holder`) sebagai fitur prediktif terkuat saat pendaftaran.

2. Tantangan Adaptasi Akademis dan Karakteristik Jurusan
Selain faktor biaya, ketidaksesuaian minat dan kesulitan akademis di awal semester memegang peranan krusial:
* **Jurusan Risiko Tinggi:** Program studi seperti Equinculture (55,3%) dan Informatics Engineering (54,1%) mencatat angka kegagalan retensi tertinggi. 
* **Manajemen Waktu:** Mahasiswa kelas malam (Management Evening) memiliki tingkat dropout yang tinggi (50,7%), menunjukkan kesulitan dalam membagi waktu antara bekerja dan belajar.
* **Prestasi Awal:** Hasil analisis menunjukkan bahwa mahasiswa dengan nilai rendah atau nilai nol pada Semester 1 cenderung memiliki proporsi status Dropout yang lebih tinggi dibandingkan mahasiswa dengan capaian akademis yang lebih baik. Pola ini mengindikasikan adanya asosiasi antara performa akademis awal dan status akhir mahasiswa. Meskipun demikian, temuan tersebut tidak membuktikan bahwa rendahnya nilai Semester 1 secara langsung menyebabkan mahasiswa mengalami dropout.

3. Profil Demografis Mahasiswa Rawan
* **Faktor Usia:** Mahasiswa baru yang mendaftar pada usia dewasa (25 tahun ke atas) memiliki tingkat *dropout* yang melonjak drastis hingga melebihi 50% di seluruh sub-kelompok usia.
* **Faktor Gender:** Mahasiswa laki-laki teridentifikasi memiliki proporsi dan kerentanan dropout yang lebih besar yaitu 45,05% dibandingkan mahasiswa perempuan yaitu 25,10%.

### Rekomendasi Action Items
Untuk mewujudkan tujuan mendeteksi mahasiswa berisiko secepat mungkin agar dapat segera diberikan bimbingan khusus, institut dapat menerapkan strategi berlapis berikut:

1. Deteksi Dini Fase 1 (Sesaat Setelah Registrasi Selesai):
- Menjalankan model prediksi (Random Forest) tepat setelah masa registrasi dan pembayaran administrasi awal ditutup. Fitur finansial (Tuition_fees_up_to_date dan Debtor) pada momen ini sudah tercatat dan siap digunakan sebagai input model.
- Prioritas Intervensi: Mahasiswa berusia di atas 25 tahun, laki-laki, yang masuk ke jurusan dengan tingkat kesulitan tinggi (Informatics/Equinculture), atau yang tercatat menunggak pembayaran administrasi awal wajib langsung dimasukkan ke dalam daftar pemantauan awal.

2. Sistem Mitigasi Finansial Proaktif:
- Melakukan pendekatan personal sebelum semester berjalan untuk mendiskusikan opsi bantuan keuangan (beasiswa kemitraan, skema cicilan UKT, atau dispensasi) bagi mahasiswa yang terdeteksi menunggak atau terlambat melakukan pembayaran UKT pada penutupan registrasi.

3. Deteksi Fase 2 (Evaluasi Tengah Semester 1):
- Begitu perkuliahan berjalan, integrasikan data keaktifan presensi dan nilai tugas pertama. Mahasiswa yang meluluskan sedikit mata kuliah atau memperoleh nilai rata-rata di bawah batas aman di semester pertama harus langsung diarahkan ke Pusat Bimbingan Konseling Akademis untuk pendampingan intensif sebelum mereka memutuskan untuk mengundurkan diri.