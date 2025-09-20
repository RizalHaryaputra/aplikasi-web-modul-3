import streamlit as st

st.title("🎨 Demo Kustomisasi Tema di Streamlit")

st.write("Tema ini menggunakan konfigurasi dari file `.streamlit/config.toml`.")

# Widget sederhana untuk demo
name = st.text_input("Masukkan nama kamu:")
age = st.slider("Pilih umur:", 0, 100, 20)

if st.button("Tampilkan"):
    st.success(f"Halo {name}, umur kamu {age} tahun!")

st.info("Coba ubah warna tema di config.toml lalu jalankan ulang `streamlit run app.py`.")
