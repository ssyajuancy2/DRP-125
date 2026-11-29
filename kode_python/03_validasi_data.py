
import pandas as pd

# ==================================================
# 1. MEMBACA DATA HASIL STANDARISASI
# ==================================================

df = pd.read_csv(
    "data_hasil_cleaning/02_standarisasi_teks.csv"
)

print("======================================")
print("       VALIDASI DATA TRANSJAKARTA")
print("======================================")


# ==================================================
# 2. MEMERIKSA UKURAN DATA
# ==================================================

print("\n1. UKURAN DATASET")

print("Jumlah baris:", df.shape[0])
print("Jumlah kolom:", df.shape[1])
print("Ukuran dataset:", df.shape)


# ==================================================
# 3. MEMERIKSA INFORMASI TIPE DATA
# ==================================================

print("\n2. INFORMASI DATASET")

df.info()


# ==================================================
# 4. MEMERIKSA MISSING VALUES
# ==================================================

print("\n3. PEMERIKSAAN MISSING VALUES")

# Menghitung jumlah data kosong setiap kolom
jumlah_kosong = df.isna().sum()

# Menghitung persentase data kosong
persentase_kosong = (
    df.isna().sum() / len(df) * 100
)

# Membuat tabel ringkasan missing values
tabel_missing = pd.DataFrame({
    "Jumlah Kosong": jumlah_kosong,
    "Persentase (%)": persentase_kosong
})

# Menampilkan hanya kolom yang memiliki data kosong
print(
    tabel_missing[tabel_missing["Jumlah Kosong"] > 0]
    .round(2)
)

# Menghitung total missing values
print("\nTotal seluruh data kosong:", df.isna().sum().sum())


# ==================================================
# 5. MEMERIKSA DATA DUPLIKAT
# ==================================================

print("\n4. PEMERIKSAAN DUPLIKAT")

print(
    "Jumlah baris duplikat:",
    df.duplicated().sum()
)

print(
    "Jumlah TransID unik:",
    df["transID"].nunique()
)

print(
    "Jumlah kartu pelanggan unik:",
    df["payCardID"].nunique()
)


# ==================================================
# 6. MEMERIKSA POLA MISSING VALUES TAP-OUT
# ==================================================

print("\n5. ANALISIS MISSING VALUES TAP-OUT")

# Menentukan kolom yang berkaitan dengan informasi tap-out
kolom_tapout = [
    "tapOutStops",
    "tapOutStopsName",
    "tapOutStopsLat",
    "tapOutStopsLon",
    "stopEndSeq",
    "tapOutTime"
]

# Menghitung baris yang seluruh kolom tap-out-nya kosong
semua_kosong = df[kolom_tapout].isna().all(axis=1).sum()

# Menghitung baris yang minimal satu kolom tap-out-nya kosong
sebagian_kosong = df[kolom_tapout].isna().any(axis=1).sum()

print(
    "Semua kolom tap-out kosong:",
    semua_kosong
)

print(
    "Minimal satu kolom tap-out kosong:",
    sebagian_kosong
)


# ==================================================
# 7. MEMERIKSA MISSING VALUES CORRIDOR
# ==================================================

print("\n6. ANALISIS DATA CORRIDOR")

# Memeriksa data corridorID dan corridorName
corridor_keduanya_kosong = (
    df["corridorID"].isna() &
    df["corridorName"].isna()
).sum()

corridor_salah_satu_kosong = (
    df["corridorID"].isna() |
    df["corridorName"].isna()
).sum()

print(
    "corridorID dan corridorName kosong bersamaan:",
    corridor_keduanya_kosong
)

print(
    "Minimal salah satu kolom corridor kosong:",
    corridor_salah_satu_kosong
)


# ==================================================
# 8. MEMERIKSA DATA PEMBAYARAN
# ==================================================

print("\n7. ANALISIS DATA PEMBAYARAN")

print(
    "Jumlah pembayaran kosong:",
    df["payAmount"].isna().sum()
)

print(
    "Jumlah pembayaran bernilai 0:",
    (df["payAmount"] == 0).sum()
)

print(
    "Jumlah pembayaran negatif:",
    (df["payAmount"] < 0).sum()
)

# Menampilkan contoh transaksi dengan pembayaran kosong
print("\nContoh data dengan pembayaran kosong:")

print(
    df[df["payAmount"].isna()].head()
)


# ==================================================
# 9. MEMERIKSA NILAI NUMERIK
# ==================================================

print("\n8. STATISTIK DESKRIPTIF")

kolom_numerik = df.select_dtypes(
    include="number"
).columns

print(df[kolom_numerik].describe().T)


# ==================================================
# 10. MENYIMPAN DATA HASIL VALIDASI
# ==================================================

print("\n9. MENYIMPAN DATA HASIL CLEANING")

df.to_csv(
    "data_hasil_cleaning/03_data_bersih.csv",
    index=False
)

print("Jumlah data akhir:", len(df))
print("Jumlah kolom akhir:", len(df.columns))

print("\n======================================")
print("       DATA CLEANING SELESAI")
print("======================================")
print("File 03_data_bersih.csv berhasil disimpan.")

