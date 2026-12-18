
import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================
# 1. KONFIGURASI DASHBOARD
# ==================================

st.set_page_config(
    page_title="Dashboard Transjakarta",
    page_icon="🚌",
    layout="wide"
)

# Tampilan Dashboard
st.markdown("""
<style>
    .stApp {
        background-color: #F5F8FC;
    }

    h1 {
        color: #123B66;
        font-weight: bold;
    }

    h2, h3 {
        color: #1E4E79;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #DCE5EF;
    }

    [data-testid="stSidebar"] {
        background-color: #EAF1F8;
    }
</style>
""", unsafe_allow_html=True)


# ==================================
# 2. MEMBACA DATA
# ==================================

@st.cache_data
def load_data():
    data = pd.read_csv(
        "data_hasil_cleaning/03_data_bersih.csv"
    )

    data["tapInTime"] = pd.to_datetime(
        data["tapInTime"], errors="coerce"
    )

    data["payAmount"] = pd.to_numeric(
        data["payAmount"], errors="coerce"
    )

    return data


df = load_data()


# ==================================
# 3. JUDUL DASHBOARD
# ==================================

st.title("🚌 Dashboard Analisis Transjakarta")

st.write(
    "Analisis Data Transaksi Pengguna Transjakarta"
)

st.divider()


# ==================================
# 4. FILTER DATA
# ==================================

st.sidebar.header("Filter Data")

tanggal = df["tapInTime"].dropna()

if len(tanggal) > 0:

    tanggal_awal = tanggal.min().date()
    tanggal_akhir = tanggal.max().date()

    rentang_tanggal = st.sidebar.date_input(
        "Pilih Rentang Tanggal",
        value=(tanggal_awal, tanggal_akhir)
    )

else:
    rentang_tanggal = None


koridor = st.sidebar.multiselect(
    "Pilih Koridor",
    sorted(df["corridorName"].dropna().unique())
)

bank = st.sidebar.multiselect(
    "Pilih Bank",
    sorted(df["payCardBank"].dropna().unique())
)

jenis_kelamin = st.sidebar.multiselect(
    "Pilih Jenis Kelamin",
    sorted(df["payCardSex"].dropna().unique())
)


# ==================================
# 5. PROSES FILTER
# ==================================

data = df.copy()

if rentang_tanggal and len(rentang_tanggal) == 2:

    data = data[
        (data["tapInTime"].dt.date >= rentang_tanggal[0]) &
        (data["tapInTime"].dt.date <= rentang_tanggal[1])
    ]


if koridor:
    data = data[
        data["corridorName"].isin(koridor)
    ]


if bank:
    data = data[
        data["payCardBank"].isin(bank)
    ]


if jenis_kelamin:
    data = data[
        data["payCardSex"].isin(jenis_kelamin)
    ]


# ==================================
# 6. KPI
# ==================================

st.subheader("Ringkasan Data")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Transaksi",
    f"{len(data):,}"
)

col2.metric(
    "Total Pendapatan",
    f"Rp {data['payAmount'].sum()/1000000:.1f} jt"
)

col3.metric(
    "Jumlah Kartu Unik",
    f"{data['payCardID'].nunique():,}"
)

col4.metric(
    "Jumlah Koridor",
    f"{data['corridorID'].nunique():,}"
)

st.divider()


# ==================================
# 7. VISUALISASI DAN ANALISIS
# ==================================

st.subheader("Visualisasi dan Analisis Data")


if len(data) == 0:

    st.warning(
        "Tidak ada data yang sesuai dengan filter yang dipilih."
    )

else:

    # ----------------------------------
    # GRAFIK 1: TRANSAKSI BERDASARKAN KORIDOR
    # ----------------------------------

    st.write("### 1. Koridor dengan Transaksi Terbanyak")

    st.info(
        "**Pertanyaan Analisis:** "
        "Koridor mana yang memiliki jumlah transaksi terbanyak?"
    )

    transaksi_koridor = (
        data.groupby("corridorName")
        .size()
        .reset_index(name="Jumlah Transaksi")
        .sort_values(
            "Jumlah Transaksi",
            ascending=False
        )
        .head(10)
    )

    fig1 = px.bar(
        transaksi_koridor,
        x="corridorName",
        y="Jumlah Transaksi",
        title="10 Koridor dengan Transaksi Terbanyak",
        text="Jumlah Transaksi",
        color="Jumlah Transaksi",
        color_continuous_scale="Blues"
    )

    fig1.update_layout(
        xaxis_title="Nama Koridor",
        yaxis_title="Jumlah Transaksi",
        showlegend=False
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    # Analisis otomatis koridor

    koridor_tertinggi = transaksi_koridor.iloc[0]

    koridor_terendah = transaksi_koridor.iloc[-1]

    st.success(
        f"""
        **Hasil Analisis:**

        Koridor dengan transaksi tertinggi adalah
        **{koridor_tertinggi['corridorName']}**
        dengan **{int(koridor_tertinggi['Jumlah Transaksi']):,} transaksi**.

        Sementara itu, koridor dengan transaksi terendah
        dalam 10 besar adalah
        **{koridor_terendah['corridorName']}**
        dengan **{int(koridor_terendah['Jumlah Transaksi']):,} transaksi**.
        """
    )

    st.write("**Rekomendasi Keputusan:**")

    st.write(
        "Pengelola Transjakarta dapat mempertimbangkan "
        "penyesuaian jumlah armada dan frekuensi keberangkatan "
        "pada koridor dengan transaksi tertinggi. "
        "Evaluasi juga perlu dilakukan pada koridor dengan "
        "jumlah transaksi lebih rendah untuk mengetahui "
        "kebutuhan dan pola pelayanan penumpang."
    )

    st.divider()


    # ----------------------------------
    # GRAFIK 2: TRANSAKSI BERDASARKAN JAM
    # ----------------------------------

    st.write("### 2. Pola Transaksi Berdasarkan Jam")

    st.info(
        "**Pertanyaan Analisis:** "
        "Pada jam berapa transaksi Transjakarta paling tinggi?"
    )

    data["Jam"] = data["tapInTime"].dt.hour

    transaksi_jam = (
        data.groupby("Jam")
        .size()
        .reset_index(name="Jumlah Transaksi")
    )

    fig2 = px.line(
        transaksi_jam,
        x="Jam",
        y="Jumlah Transaksi",
        markers=True,
        title="Jumlah Transaksi Berdasarkan Jam"
    )

    fig2.update_traces(
        line=dict(width=3),
        marker=dict(size=8)
    )

    fig2.update_layout(
        xaxis_title="Jam",
        yaxis_title="Jumlah Transaksi",
        xaxis=dict(dtick=1)
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # Analisis otomatis jam

    jam_tertinggi = transaksi_jam.loc[
        transaksi_jam["Jumlah Transaksi"].idxmax()
    ]

    jam_terendah = transaksi_jam.loc[
        transaksi_jam["Jumlah Transaksi"].idxmin()
    ]

    st.success(
        f"""
        **Hasil Analisis:**

        Jumlah transaksi tertinggi terjadi pada pukul
        **{int(jam_tertinggi['Jam']):02d}.00**
        dengan **{int(jam_tertinggi['Jumlah Transaksi']):,} transaksi**.

        Sementara itu, jumlah transaksi terendah terjadi pada pukul
        **{int(jam_terendah['Jam']):02d}.00**
        dengan **{int(jam_terendah['Jumlah Transaksi']):,} transaksi**.
        """
    )

    st.write("**Rekomendasi Keputusan:**")

    st.write(
        "Pengelola Transjakarta dapat mempertimbangkan "
        "penambahan armada dan frekuensi keberangkatan "
        "pada jam dengan jumlah transaksi tertinggi. "
        "Hal ini bertujuan untuk mengurangi kepadatan "
        "dan meningkatkan kenyamanan penumpang."
    )

    st.divider()


    # ----------------------------------
    # GRAFIK 3: TRANSAKSI BERDASARKAN BANK
    # ----------------------------------

    st.write("### 3. Distribusi Transaksi Berdasarkan Bank")

    st.info(
        "**Pertanyaan Analisis:** "
        "Metode pembayaran atau bank apa yang paling banyak digunakan?"
    )

    transaksi_bank = (
        data.groupby("payCardBank")
        .size()
        .reset_index(name="Jumlah Transaksi")
        .sort_values(
            "Jumlah Transaksi",
            ascending=False
        )
    )

    fig3 = px.pie(
        transaksi_bank,
        names="payCardBank",
        values="Jumlah Transaksi",
        title="Persentase Transaksi Berdasarkan Bank",
        hole=0.35
    )

    fig3.update_traces(
        textposition="inside",
        textinfo="percent+label"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    # Analisis otomatis bank

    bank_tertinggi = transaksi_bank.iloc[0]

    bank_terendah = transaksi_bank.iloc[-1]

    total_bank = transaksi_bank["Jumlah Transaksi"].sum()

    persentase_tertinggi = (
        bank_tertinggi["Jumlah Transaksi"]
        / total_bank * 100
    )

    persentase_terendah = (
        bank_terendah["Jumlah Transaksi"]
        / total_bank * 100
    )

    st.success(
        f"""
        **Hasil Analisis:**

        Bank dengan transaksi terbanyak adalah
        **{bank_tertinggi['payCardBank']}**
        dengan **{persentase_tertinggi:.2f}%**
        dari keseluruhan transaksi.

        Sementara itu, transaksi paling sedikit berasal dari
        **{bank_terendah['payCardBank']}**
        dengan persentase **{persentase_terendah:.2f}%**.
        """
    )

    st.write("**Rekomendasi Keputusan:**")

    st.write(
        "Pengelola Transjakarta dapat mempertahankan "
        "kerja sama dengan penyedia pembayaran yang banyak digunakan "
        "serta meningkatkan sosialisasi metode pembayaran "
        "lainnya agar pengguna memiliki lebih banyak pilihan."
    )


# ==================================
# 8. TABEL DATASET
# ==================================

st.divider()

st.subheader("Dataset Hasil Cleaning")

st.write(
    "Berikut merupakan data transaksi Transjakarta "
    "yang telah melalui proses cleaning."
)

# Menyembunyikan identitas pribadi pengguna

kolom_tampil = [
    kolom for kolom in data.columns
    if kolom not in ["payCardID", "payCardName"]
]

st.dataframe(
    data[kolom_tampil],
    use_container_width=True
)

st.caption(
    f"Jumlah data yang ditampilkan: {len(data):,} baris"
)
