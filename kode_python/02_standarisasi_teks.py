
import pandas as pd

# Membaca hasil penghapusan duplikat
df = pd.read_csv(
    "data_hasil_cleaning/01_tanpa_duplikat.csv"
)

# Mengidentifikasi kolom yang bertipe teks
kolom_teks = df.select_dtypes(include="object").columns

# Menghapus spasi berlebih pada setiap kolom teks
for kolom in kolom_teks:
    df[kolom] = df[kolom].str.strip()

# Menentukan kolom yang perlu diseragamkan
kolom_standar = [
    "payCardSex",
    "corridorName",
    "tapInStopsName",
    "tapOutStopsName"
]

# Menyeragamkan format huruf
for kolom in kolom_standar:
    df[kolom] = df[kolom].str.title()

# Menyimpan hasil standarisasi
df.to_csv(
    "data_hasil_cleaning/02_standarisasi_teks.csv",
    index=False
)

print("Standarisasi teks berhasil!")
print("Ukuran data:", df.shape)

# Menampilkan contoh hasil standarisasi
for kolom in kolom_standar:
    print("\n", kolom)
    print(df[kolom].value_counts().head())
