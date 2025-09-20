import streamlit as st

# Callback untuk tombol reset
def reset_name():
    st.session_state["name"] = ""   # reset nilai input ke kosong

st.title("Demo Session State & Callback")

# Input teks dengan session state
name = st.text_input("Masukkan nama:", key="name")

# Tombol untuk menyapa
if st.button("Sapa"):
    st.write(f"Halo, {st.session_state.name} 👋")

# Tombol reset dengan callback
st.button("Reset", on_click=reset_name)
