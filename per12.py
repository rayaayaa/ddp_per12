import streamlit as st
import pandas as pd

st.title("pengeluaran keuangan mahasiswa")
file = st.sidebar.file_uploader(
    "Unggah CSV", type="csv")

if file is not None:
    df = pd.read_csv(file)
    
    Tanggal = st.sidebar.selectbox(
    "Tanggal", df["Tanggal"].unique())
    data = df[df["Tanggal"] == Tanggal]
    total = data["Jumlah"].sum()
    rata = round(data["Jumlah"].mean(), 1)

    kol1, kol2, kol3 = st.columns(3)
    kol1.metric("Jumlah Transaksi", len(data))
    kol2.metric("Total Pengeluaran", f"Rp {total:,.0f}")
    kol3.metric("Rata-rata Pengeluaran", f"Rp {rata:,.0f}")

    tab1, tab2 = st.tabs(["Tabel", "Grafik"])
    tab1.dataframe(data)
    tab2.bar_chart(data, x="Keterangan", y="Jumlah")
else:
    st.info("Unggah CSV: Tanggal, keterangan, kategori, jumlah")