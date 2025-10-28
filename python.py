import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Kalkulator Hasil Panen",
    page_icon="🌾",
    layout="centered"
)

# Judul aplikasi
st.title("🌾 Kalkulator Hasil Panen Pertanian")
st.markdown("---")

# Penjelasan aplikasi
with st.expander("ℹ️ Cara Menggunakan Kalkulator Ini"):
    st.write("""
    **Panduan Penggunaan:**
    1. Pilih jenis tanaman yang Anda panen
    2. Masukkan luas lahan (dalam hektar)
    3. Masukkan total hasil panen (dalam kg atau ton)
    4. Masukkan harga jual per kg
    5. Masukkan semua biaya produksi yang dikeluarkan
    6. Klik tombol **Hitung Hasil Panen** untuk melihat analisis lengkap
    
    Aplikasi akan menghitung:
    - Total pendapatan kotor (hasil penjualan)
    - Total biaya produksi
    - Pendapatan bersih (keuntungan)
    - Produktivitas per hektar
    - Margin keuntungan
    """)

st.markdown("---")

# Input data tanaman
st.subheader("📋 Data Tanaman & Hasil Panen")

col1, col2 = st.columns(2)

with col1:
    jenis_tanaman = st.selectbox(
        "Jenis Tanaman:",
        ["Padi", "Jagung", "Kedelai", "Cabai", "Tomat", 
         "Bawang Merah", "Kentang", "Singkong", "Ubi Jalar", "Lainnya"]
    )
    
    if jenis_tanaman == "Lainnya":
        jenis_tanaman_custom = st.text_input("Sebutkan jenis tanaman:")
        if jenis_tanaman_custom:
            jenis_tanaman = jenis_tanaman_custom

with col2:
    luas_lahan = st.number_input(
        "Luas Lahan (hektar):",
        min_value=0.01,
        value=1.0,
        step=0.1,
        format="%.2f"
    )

col3, col4 = st.columns(2)

with col3:
    satuan_panen = st.selectbox("Satuan Hasil Panen:", ["Kilogram (kg)", "Ton"])
    
with col4:
    if satuan_panen == "Ton":
        hasil_panen = st.number_input(
            "Total Hasil Panen (ton):",
            min_value=0.0,
            value=5.0,
            step=0.1,
            format="%.2f"
        )
        hasil_panen_kg = hasil_panen * 1000
    else:
        hasil_panen = st.number_input(
            "Total Hasil Panen (kg):",
            min_value=0.0,
            value=5000.0,
            step=10.0,
            format="%.2f"
        )
        hasil_panen_kg = hasil_panen

harga_jual = st.number_input(
    "Harga Jual per Kg (Rp):",
    min_value=0,
    value=5000,
    step=100
)

st.markdown("---")

# Input biaya produksi
st.subheader("💰 Biaya Produksi")

col5, col6 = st.columns(2)

with col5:
    biaya_benih = st.number_input("Biaya Benih/Bibit (Rp):", min_value=0, value=500000, step=10000)
    biaya_pupuk = st.number_input("Biaya Pupuk (Rp):", min_value=0, value=800000, step=10000)
    biaya_pestisida = st.number_input("Biaya Pestisida (Rp):", min_value=0, value=300000, step=10000)

with col6:
    biaya_tenaga_kerja = st.number_input("Biaya Tenaga Kerja (Rp):", min_value=0, value=2000000, step=50000)
    biaya_sewa_lahan = st.number_input("Biaya Sewa Lahan (Rp):", min_value=0, value=0, step=50000)
    biaya_lainnya = st.number_input("Biaya Lain-lain (Rp):", min_value=0, value=200000, step=10000)

st.markdown("---")

# Tombol hitung
if st.button("🧮 Hitung Hasil Panen", type="primary", use_container_width=True):
    
    # Perhitungan
    pendapatan_kotor = hasil_panen_kg * harga_jual
    total_biaya = (biaya_benih + biaya_pupuk + biaya_pestisida + 
                   biaya_tenaga_kerja + biaya_sewa_lahan + biaya_lainnya)
    pendapatan_bersih = pendapatan_kotor - total_biaya
    produktivitas = hasil_panen_kg / luas_lahan
    
    if pendapatan_kotor > 0:
        margin_keuntungan = (pendapatan_bersih / pendapatan_kotor) * 100
    else:
        margin_keuntungan = 0
    
    # Tampilkan hasil
    st.markdown("---")
    st.subheader("📊 Hasil Analisis Panen")
    
    # Ringkasan tanaman
    st.info(f"**Tanaman:** {jenis_tanaman} | **Luas Lahan:** {luas_lahan} ha | **Hasil Panen:** {hasil_panen_kg:,.0f} kg")
    
    # Metrik utama
    col7, col8, col9 = st.columns(3)
    
    with col7:
        st.metric(
            label="💵 Pendapatan Kotor",
            value=f"Rp {pendapatan_kotor:,.0f}",
            help="Total hasil penjualan sebelum dikurangi biaya"
        )
    
    with col8:
        st.metric(
            label="💸 Total Biaya Produksi",
            value=f"Rp {total_biaya:,.0f}",
            help="Total semua biaya yang dikeluarkan"
        )
    
    with col9:
        delta_color = "normal" if pendapatan_bersih >= 0 else "inverse"
        st.metric(
            label="✨ Pendapatan Bersih",
            value=f"Rp {pendapatan_bersih:,.0f}",
            delta=f"{margin_keuntungan:.1f}% margin",
            help="Keuntungan setelah dikurangi semua biaya"
        )
    
    # Status keuntungan
    if pendapatan_bersih > 0:
        st.success(f"🎉 **Selamat!** Anda mendapat keuntungan sebesar **Rp {pendapatan_bersih:,.0f}**")
    elif pendapatan_bersih == 0:
        st.warning("⚖️ **Impas!** Pendapatan sama dengan biaya produksi")
    else:
        st.error(f"⚠️ **Rugi!** Anda mengalami kerugian sebesar **Rp {abs(pendapatan_bersih):,.0f}**")
    
    st.markdown("---")
    
    # Detail perhitungan
    st.subheader("📈 Detail Perhitungan")
    
    col10, col11 = st.columns(2)
    
    with col10:
        st.markdown("**Rincian Pendapatan:**")
        st.write(f"- Hasil Panen: {hasil_panen_kg:,.0f} kg")
        st.write(f"- Harga per kg: Rp {harga_jual:,.0f}")
        st.write(f"- **Total Pendapatan Kotor: Rp {pendapatan_kotor:,.0f}**")
    
    with col11:
        st.markdown("**Rincian Biaya Produksi:**")
        st.write(f"- Benih/Bibit: Rp {biaya_benih:,.0f}")
        st.write(f"- Pupuk: Rp {biaya_pupuk:,.0f}")
        st.write(f"- Pestisida: Rp {biaya_pestisida:,.0f}")
        st.write(f"- Tenaga Kerja: Rp {biaya_tenaga_kerja:,.0f}")
        st.write(f"- Sewa Lahan: Rp {biaya_sewa_lahan:,.0f}")
        st.write(f"- Lain-lain: Rp {biaya_lainnya:,.0f}")
        st.write(f"- **Total Biaya: Rp {total_biaya:,.0f}**")
    
    st.markdown("---")
    
    # Analisis produktivitas
    st.subheader("🎯 Analisis Produktivitas")
    
    col12, col13 = st.columns(2)
    
    with col12:
        st.metric(
            label="Produktivitas per Hektar",
            value=f"{produktivitas:,.0f} kg/ha"
        )
        st.metric(
            label="Pendapatan per Hektar",
            value=f"Rp {pendapatan_kotor/luas_lahan:,.0f}"
        )
    
    with col13:
        st.metric(
            label="Keuntungan per Hektar",
            value=f"Rp {pendapatan_bersih/luas_lahan:,.0f}"
        )
        st.metric(
            label="Margin Keuntungan",
            value=f"{margin_keuntungan:.1f}%"
        )
    
    # Rekomendasi
    st.markdown("---")
    st.subheader("💡 Rekomendasi")
    
    if margin_keuntungan < 0:
        st.warning("""
        **Saran untuk meningkatkan keuntungan:**
        - 🔍 Evaluasi biaya produksi yang terlalu tinggi
        - 📈 Cari pembeli dengan harga jual lebih tinggi
        - 🌱 Tingkatkan produktivitas hasil panen per hektar
        - 💰 Kurangi biaya operasional yang tidak perlu
        """)
    elif margin_keuntungan < 20:
        st.info("""
        **Keuntungan Anda cukup tipis, pertimbangkan:**
        - 📊 Analisis efisiensi penggunaan pupuk dan pestisida
        - 🤝 Bergabung dengan kelompok tani untuk mendapat harga input lebih murah
        - 🎯 Fokus pada peningkatan kualitas hasil panen
        """)
    else:
        st.success("""
        **Hasil panen Anda sangat baik! Pertahankan dengan:**
        - ✅ Terus terapkan praktik pertanian yang sudah berjalan
        - 📚 Tingkatkan pengetahuan tentang teknik budidaya
        - 💪 Pertimbangkan untuk ekspansi lahan atau diversifikasi tanaman
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <small>Kalkulator Hasil Panen Pertanian v1.0<br>
    Dibuat untuk membantu petani menghitung dan menganalisis hasil panen</small>
</div>
""", unsafe_allow_html=True)
