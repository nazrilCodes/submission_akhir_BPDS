# Jaya Jaya Insitut – Monitoring Dashboard Dropout Rate

README ini menjelaskan cara menjalankan dashboard Metabase dari file backup `metabase.db.mv.db` menggunakan Docker.

## 1. Persyaratan

Pastikan komputer penerima sudah memiliki:

- Docker Desktop (Windows) atau Docker Engine (Linux/macOS).
- Koneksi internet untuk mengunduh image Metabase dan mengakses database sumber.
- File backup `metabase.db.mv.db` yang disertakan bersama proyek.
- Akses jaringan dan kredensial database Supabase yang diperlukan agar kartu dashboard dapat mengambil data.

## 2. Versi Metabase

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

## 3. Menyiapkan file backup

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

## 4. Menjalankan Metabase di Docker

Langkah berikut menggunakan **Windows Command Prompt (CMD)**. Jika menggunakan PowerShell, perintah Docker yang sama dapat dijalankan dengan path file yang sesuai.

### 4.1 Unduh image Metabase sesuai versi

Gunakan versi `v0.66.1.2` sesuai versi Metabase yang digunakan saat backup dibuat.

```cmd
 docker pull metabase/metabase:v0.66.1.2
```

### 4.2 Buat container Metabase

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

### 4.3 Hentikan container

```cmd
 docker stop metabase
```

### 4.4 Salin file backup ke dalam container

Sesuaikan path sumber jika file disimpan di folder yang berbeda.

```cmd
 docker cp "C:\JayaJayaInstitut\BackupMetabase\metabase.db.mv.db" metabase:/metabase.db/metabase.db.mv.db
```

Perintah tersebut menyalin database backup dari komputer penerima ke lokasi database internal Metabase di dalam container.

### 4.5 Jalankan kembali container

```cmd
 docker start metabase
```

Periksa log untuk memastikan Metabase berhasil membaca database:

```cmd
 docker logs -f metabase
```

Jangan menyalin atau mengganti file database saat Metabase sedang berjalan. Hentikan container terlebih dahulu agar file H2 tidak sedang digunakan.

## 5. Mengakses dashboard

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

## 6. Koneksi ke Supabase

File `metabase.db.mv.db` merupakan database internal aplikasi Metabase. File tersebut menyimpan konfigurasi aplikasi, dashboard, pertanyaan, Collection, dan informasi akun; file ini **bukan** salinan dataset di Supabase.

Agar visualisasi menampilkan data, komputer penerima harus dapat terhubung ke internet dan database Supabase yang digunakan proyek. Jika koneksi database tidak tersedia atau kredensial koneksinya tidak valid, dashboard mungkin terbuka tetapi kartu visualisasi dapat gagal memuat data.

Apabila koneksi Supabase gagal, Administrator Metabase perlu memeriksa **Admin settings → Databases**, lalu memastikan host, port, nama database, username, password, dan SSL sesuai dengan konfigurasi Supabase. Jangan memasukkan `anon key` atau `service_role key` sebagai password PostgreSQL.

Jika instalasi sumber menggunakan `MB_ENCRYPTION_SECRET_KEY` untuk mengenkripsi informasi koneksi, kunci yang sama juga diperlukan ketika memulihkan database aplikasi tersebut.

## 7. Pemeriksaan dan pemecahan masalah

| Masalah | Pemeriksaan / solusi |
|---|---|
| `docker run` menyatakan nama container sudah digunakan | Periksa `docker ps -a`. Jika container `metabase` sudah ada, jangan membuat container kedua dengan nama yang sama. Gunakan container tersebut dan lanjutkan dari langkah 4.3. |
| Halaman `localhost:3000` tidak terbuka | Jalankan `docker ps -a` dan `docker logs metabase`. Pastikan container berjalan dan port 3000 tidak digunakan aplikasi lain. |
| Login ditolak | Pastikan email dan password yang digunakan benar-benar tersimpan pada file backup. Kredensial contoh di README hanya berlaku jika sudah disetel sebelum backup dibuat. |
| Dashboard terbuka tetapi grafik gagal memuat data | Periksa koneksi internet, akses Supabase, kredensial PostgreSQL, dan pengaturan SSL pada Metabase. |
| Metabase gagal membaca database | Pastikan nama file di komputer penerima adalah `metabase.db.mv.db`, file tersalin ke `/metabase.db/metabase.db.mv.db`, dan image yang digunakan adalah `metabase/metabase:v0.66.1.2`. Periksa log container. |
| Port 3000 sudah digunakan | Jalankan container dengan pemetaan port lain, misalnya `-p 3001:3000`, lalu buka `http://localhost:3001`. |

## 8. Perintah Docker ringkas

Jika container `metabase` sudah dibuat dan sedang berjalan, proses pemulihan file backup dapat dilakukan dengan urutan berikut di CMD:

```cmd
 docker stop metabase
 docker cp "C:\JayaJayaInstitut\BackupMetabase\metabase.db.mv.db" metabase:/metabase.db/metabase.db.mv.db
 docker start metabase
```

Setelah container aktif, akses `http://localhost:3000` melalui browser.

## 9. Catatan keamanan

- File `metabase.db.mv.db` dapat memuat informasi akun dan konfigurasi koneksi database. Simpan dan bagikan hanya melalui media yang aksesnya dibatasi.
- Ganti password contoh sebelum penggunaan yang terekspos ke internet. `root123` adalah password lemah dan hanya dicantumkan sebagai kredensial demonstrasi apabila memang diwajibkan untuk pengumpulan.
- Jangan mengekspos port Metabase ke internet tanpa HTTPS dan pengaturan keamanan yang sesuai.
- Untuk penggunaan production jangka panjang, pertimbangkan PostgreSQL sebagai application database Metabase dan siapkan backup berkala. H2 lebih sesuai untuk demonstrasi dan penggunaan sederhana.

---

**Nama dashboard:** Jaya Jaya Institut - Monitoring Dahboard Dropout Rate 
**Sumber data:** Supabase PostgreSQL  
**Aplikasi visualisasi:** Metabase `v0.66.1.2`