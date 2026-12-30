import streamlit as st

st.set_page_config(page_title="SinyalToko", page_icon="📊")
st.title("SinyalToko")
st.write("Data tokomu jadi sinyal: kapan gas, kapan rem.")

file = st.file_uploader("Laporan toko", type=["xlsx", "csv"])
if file is not None:
    st.success(f"File diterima: {file.name}")
