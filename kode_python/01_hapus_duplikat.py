
import pandas as pd

# Membaca dataset mentah
df = pd.read_csv("data_mentah/dfTransjakarta.csv")

# Menampilkan jumlah data sebelum penghapusan
print("Jumlah data awal:", len(df))

# Menghitung jumlah baris yang duplikat
print("Jumlah data duplikat:", df.duplicated().sum())

# Menghapus baris yang benar-benar duplikat
df = df.drop_duplicates()

# Menampilkan jumlah data setelah penghapusan
print("Jumlah data setelah cleaning:", len(df))

# Menyimpan hasil penghapusan duplikat
df.to_csv(
    "data_hasil_cleaning/01_tanpa_duplikat.csv",
    index=False
)

print("Hasil penghapusan duplikat berhasil disimpan!")
