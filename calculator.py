import streamlit as st

# Judul aplikasi
st.title("Kalkulator Sederhana")

# Input angka dari pengguna
angka1 = st.number_input("Masukkan angka pertama:", value=0.0)
angka2 = st.number_input("Masukkan angka kedua:", value=0.0)

# Pilihan operasi
operasi = st.selectbox(
    "Pilih operasi:",
    ("Penjumlahan (+)", "Pengurangan (-)", "Perkalian (*)", "Pembagian (/)")
)

# Tombol untuk menghitung
if st.button("Hitung"):
    if operasi == "Penjumlahan (+)":
        hasil = angka1 + angka2
    elif operasi == "Pengurangan (-)":
        hasil = angka1 - angka2
    elif operasi == "Perkalian (*)":
        hasil = angka1 * angka2
    elif operasi == "Pembagian (/)":
        if angka2 == 0:
            hasil = "Error: Pembagian dengan nol!"
        else:
            hasil = angka1 / angka2

    st.subheader("Hasil:")
    st.write(hasil)
