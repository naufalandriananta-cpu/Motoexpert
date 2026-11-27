# MotoExpert — Sistem Pakar Diagnosa Awal Kerusakan Sepeda Motor

## 1. Identitas Proyek

- **Nama:** Naufal Adriananta Halim
- **NIM:** 253307058
- **kelas:** 3B
- **Nama Proyek:** MotoExpert
- **Jenis Proyek:** Sistem Pakar Berbasis Web
- **Mata Kuliah:** Sistem Cerdas
- **Metode:** Rule-Based
- **Teknik Inferensi:** Forward Chaining
- **Framework:** Django
- **Bahasa Pemrograman:** Python

## 2. Deskripsi Proyek

MotoExpert merupakan aplikasi sistem pakar berbasis web yang dirancang untuk membantu pengguna mengidentifikasi kemungkinan kerusakan sepeda motor berdasarkan gejala yang dialami.

Pengguna dapat memilih beberapa gejala yang terjadi pada sepeda motornya. Selanjutnya, sistem akan mencocokkan gejala tersebut dengan aturan yang tersedia di dalam knowledge base untuk menghasilkan kemungkinan diagnosis beserta deskripsi kerusakan dan aturan yang cocok.

Sistem ini menggunakan pendekatan Rule-Based dengan teknik inferensi Forward Chaining. Basis pengetahuan disimpan dalam file CSV dan diproses menggunakan Python dengan bantuan Pandas.

Hasil diagnosis yang diberikan merupakan diagnosis awal dan bukan pengganti pemeriksaan mekanik secara langsung.

## 3. Tujuan Proyek

1. Membuat aplikasi sistem pakar untuk membantu identifikasi awal kerusakan sepeda motor.
2. Menerapkan metode Rule-Based dalam pengambilan keputusan berdasarkan gejala.
3. Mengimplementasikan teknik inferensi Forward Chaining.
4. Membuat aplikasi berbasis web menggunakan Django.
5. Melakukan pengujian terhadap aturan dan hasil diagnosis yang telah disusun.

## 4. Metode yang Digunakan

### Rule-Based

Rule-Based merupakan pendekatan yang menggunakan aturan atau kondisi tertentu untuk menghasilkan keputusan. Aturan pada sistem ini disusun dalam bentuk IF-THEN dan disimpan dalam file aturan.csv.

Contoh aturan:

IF G02 AND G05 THEN D01

Artinya, apabila gejala G02 dan G05 terpenuhi, sistem akan menghasilkan kemungkinan diagnosis D01 berdasarkan aturan yang telah disusun.

### Forward Chaining

Forward Chaining merupakan teknik inferensi yang memulai proses penalaran dari fakta atau input yang diberikan, kemudian mencocokkannya dengan aturan yang tersedia untuk menghasilkan kesimpulan.

Pada MotoExpert, proses dimulai dari gejala yang dipilih pengguna, kemudian sistem memeriksa aturan yang sesuai hingga menghasilkan kemungkinan diagnosis.

## 5. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Django | Framework pengembangan aplikasi web |
| Pandas | Membaca dan mengolah data CSV |
| HTML | Membuat struktur halaman website |
| CSS | Mengatur tampilan website |
| CSV | Menyimpan gejala, diagnosis, aturan, dan data pengujian |
| Visual Studio Code | Editor kode |

## 6. Struktur Proyek

```text
MotoExpert/
├── config/
│   ├── settings.py
│   └── urls.py
├── diagnosa/
│   ├── data/
│   │   ├── gejala.csv
│   │   ├── diagnosis.csv
│   │   ├── aturan.csv
│   │   └── pengujian.csv
│   ├── templates/
│   │   ├── index.html
│   │   └── testing.html
│   ├── static/
│   │   └── style.css
│   ├── knowledge_base.py
│   ├── views.py
│   └── urls.py
├── manage.py
└── README.md
```

## 7. Basis Pengetahuan

Basis pengetahuan MotoExpert terdiri dari empat file CSV.

| File | Keterangan |
|---|---|
| gejala.csv | Menyimpan daftar gejala kerusakan sepeda motor |
| diagnosis.csv | Menyimpan daftar kemungkinan diagnosis dan deskripsi |
| aturan.csv | Menyimpan aturan hubungan antara gejala dan diagnosis |
| pengujian.csv | Menyimpan skenario pengujian sistem |

Data tersebut digunakan sebagai dasar pencocokan gejala dan pengujian sistem.

## 8. Fitur Aplikasi

- Pemilihan gejala kerusakan sepeda motor.
- Proses pencocokan gejala menggunakan aturan.
- Hasil diagnosis berdasarkan rule yang cocok.
- Informasi kode rule dan gejala pemicu.
- Halaman pengujian sistem.
- Ringkasan jumlah kasus pengujian.
- Perhitungan persentase keberhasilan pencocokan.
- Detail hasil pengujian setiap kasus.

## 9. Cara Menjalankan Aplikasi

### Persyaratan

- Python
- Django
- Pandas
- Visual Studio Code

### Langkah menjalankan aplikasi

1. Buka folder proyek MotoExpert melalui Visual Studio Code.
2. Buka terminal pada folder proyek.
3. Aktifkan virtual environment.

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Apabila Django dan Pandas belum terinstal, jalankan:

```bash
pip install django pandas
```

5. Jalankan server Django:

```bash
python manage.py runserver
```

6. Buka browser dan akses:

```text
http://127.0.0.1:8000/
```

7. Untuk mengakses halaman pengujian, buka:

```text
http://127.0.0.1:8000/pengujian/
```

## 10. Pengujian Sistem

Pengujian dilakukan menggunakan skenario kasus yang telah disusun pada file pengujian.csv.

Setiap kasus pengujian berisi kombinasi gejala, rule yang diharapkan, dan diagnosis yang diharapkan. Sistem akan menjalankan proses diagnosis dan membandingkan hasil yang diperoleh dengan hasil yang telah ditentukan.

Kasus pengujian dinyatakan lulus apabila rule dan diagnosis yang dihasilkan sesuai dengan hasil yang diharapkan.

Persentase keberhasilan pencocokan dihitung menggunakan rumus:

Persentase keberhasilan = (Jumlah kasus lulus / Total kasus pengujian) × 100%

Pengujian ini digunakan untuk mengetahui kesesuaian hasil sistem terhadap skenario pengujian yang telah disusun, bukan untuk membuktikan akurasi diagnosis pada kondisi mekanik nyata.

## 11. Sumber Pengetahuan dan Referensi

Basis pengetahuan MotoExpert disusun secara manual berdasarkan referensi umum mengenai gejala dan kemungkinan gangguan pada sistem sepeda motor, serta dirumuskan menjadi aturan untuk keperluan implementasi dan pengujian sistem.

Referensi yang dapat digunakan untuk mendukung penyusunan pengetahuan:

- Honda — Informasi pemeliharaan dan penggunaan sepeda motor serta manual pemilik sesuai model.
- Kawasaki — Informasi pemeliharaan dan troubleshooting sepeda motor sesuai model.

Referensi:

- Honda Motorcycle: https://www.honda.co.id/motor
- Kawasaki Indonesia: https://www.kawasaki-motor.co.id/

Catatan: Aturan dalam knowledge base merupakan penyederhanaan untuk kebutuhan proyek akademik dan tidak dimaksudkan sebagai panduan perbaikan teknis yang pasti.

## 12. Batasan Sistem

- Diagnosis hanya berdasarkan gejala yang tersedia dalam basis pengetahuan.
- Sistem tidak melakukan pemeriksaan langsung terhadap kondisi mekanik sepeda motor.
- Hasil diagnosis merupakan kemungkinan kerusakan, bukan kepastian.
- Sistem belum menggunakan Machine Learning.
- Penambahan aturan dan gejala memerlukan pembaruan basis pengetahuan.

## 13. Kesimpulan

MotoExpert merupakan implementasi sistem pakar berbasis web yang menggunakan pendekatan Rule-Based dan teknik inferensi Forward Chaining untuk membantu mengidentifikasi kemungkinan kerusakan sepeda motor berdasarkan gejala yang dipilih pengguna.

Dengan menggunakan Django, Python, Pandas, dan basis pengetahuan berbentuk CSV, sistem dapat melakukan pencocokan gejala, menampilkan hasil diagnosis, serta menyediakan pengujian terhadap aturan yang telah disusun.

Proyek ini menjadi penerapan konsep sistem pakar dalam mata kuliah Sistem Cerdas melalui aplikasi sederhana yang dapat digunakan dan diuji secara langsung.

---

**MotoExpert — Rule-Based Expert System**

Metode Inferensi: Forward Chaining
