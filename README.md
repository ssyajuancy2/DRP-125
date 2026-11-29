
# DRP-125
## DATA CLEANING DATASET TRANSJAKARTA

Project Data Raya dan Pemrograman - Analisis Data TransJakarta.

## 1. Deskripsi Project

Project ini merupakan tugas mata kuliah Data Raya dan Pemrograman (DRP) yang bertujuan untuk melakukan pemeriksaan, pembersihan, dan standarisasi data menggunakan Python dengan library Pandas.

Dataset yang digunakan adalah dataset transaksi Transjakarta dengan nama file `dfTransjakarta.csv`.

## 2. Informasi Dataset

- Nama dataset: Data Transjakarta
- Jumlah data awal: 37.900 baris
- Jumlah kolom: 22 kolom
- Format file: CSV
- Library: Pandas

## 3. Struktur Folder

- `data_mentah/`: Menyimpan dataset asli.
- `data_hasil_cleaning/`: Menyimpan hasil setiap tahapan data cleaning.
- `kode_python/`: Menyimpan kode Python untuk setiap tahapan.
- `.gitignore`: Mengatur file dan folder yang tidak diunggah ke GitHub.

## 4. Tahapan Data Cleaning

### Tahap 1: Pemeriksaan Data
Melakukan pemeriksaan ukuran dataset, tipe data, missing values, duplikat, konsistensi penulisan, dan statistik deskriptif.

### Tahap 2: Penghapusan Duplikat
Menggunakan `drop_duplicates()` untuk menghapus baris data yang memiliki duplikasi.

### Tahap 3: Standarisasi Teks
Melakukan standarisasi data teks menggunakan:
- `str.strip()` untuk menghapus spasi berlebih.
- `str.title()` untuk menyeragamkan format huruf pada kolom tertentu.

### Tahap 4: Validasi Data
Melakukan pemeriksaan kembali terhadap missing values, duplikat, tipe data, dan statistik deskriptif setelah proses cleaning.

## 5. File Hasil Cleaning

- `01_tanpa_duplikat.csv`
- `02_standarisasi_teks.csv`
- `03_data_bersih.csv`

## 6. Hasil Data Cleaning

Berdasarkan proses yang telah dilakukan, diperoleh hasil akhir sebanyak 37.900 baris dan 22 kolom.

Data hasil cleaning disimpan dalam format CSV dengan menggunakan parameter `index=False`.

## 7. Teknologi yang Digunakan

- Python
- Pandas
- Visual Studio Code
- Git dan GitHub

