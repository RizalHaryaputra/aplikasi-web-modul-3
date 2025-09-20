import streamlit as st
import time
import pandas as pd

# Contoh fungsi lambat (disimulasikan dengan sleep)
@st.cache
def my_slow_function(arg1, arg2):
    time.sleep(3)  # simulasi proses lambat
    return arg1 + arg2

# Persist data di disk (misalnya ambil dari URL)
@st.cache(persist=True)
def fetch_and_clean_data(url):
    # simulasi ambil data dari url (pakai DataFrame dummy)
    time.sleep(2)  # simulasi delay download
    data = pd.DataFrame({
        "Nama": ["Andi", "Budi", "Citra", "Dewi"],
        "Nilai": [88, 92, 75, 90]
    })
    return data

# UI Streamlit
st.title("Demo Cache di Streamlit")

st.subheader("Contoh my_slow_function")
st.write("Hasil penjumlahan:")
st.write(my_slow_function(5, 10))   # pertama kali lambat, berikutnya cepat

st.subheader("Contoh fetch_and_clean_data")
st.write("Data dari URL (disimulasikan):")
df = fetch_and_clean_data("http://example.com/data.csv")
st.dataframe(df)
