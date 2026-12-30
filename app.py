import streamlit as st
st.set_page_config(page_title="Cek Kondisi Toko", page_icon="📊")

st.title("Cek Kondisi Toko")
st.write("Upload laporan Shopee untuk melihat kondisi tokomu.")

file = st.file_uploader("Tinjauan Penjualan", type=["xlsx"])
if file is not None:
    st.success(f"File diterima: {file.name}")