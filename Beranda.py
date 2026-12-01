import streamlit as st

st.set_page_config(
    page_title="Dana Darurat Keluarga Petani",
    page_icon="🌱",
    layout="wide",
)

st.title("🌱 Dana Darurat Keluarga Petani")
st.subheader("Kalkulator & Prediksi Keuangan untuk Keluarga Petani Sayur")

st.markdown("""
---
**Program:** Family Strengthening YBM BRILiaN — Kampung Sayur Karjo

**Pemateri:** Ardiansyah Japlani, S.E., MBA

**Sasaran:** Ibu-ibu Kampung Sayur Karjo, Metro Utara, Kota Metro

---

### 🎯 Tujuan Aplikasi

> *"Panen bisa gagal, usaha bisa rugi, tetapi ketahanan ekonomi keluarga harus tetap terjaga."*

Aplikasi ini membantu keluarga petani sayur untuk:

1. 💵 **Pisahkan Uang Kebun & Dapur** — Agar uang belanja tidak memakan modal tanam
2. 🎯 **Target Dana Darurat & Tanam Ulang** — Dana aman untuk bertahan & memulai lagi
3. 💰 **Sisihkan Keuntungan Tiap Panen** — Rutin menabung + rekomendasi AI
4. ⚠️ **Simulasi Gagal Panen & Hindari Utang** — Bandingkan dana sendiri vs berutang
5. 🔮 **Prediksi Risiko Gagal Panen (AI)** — Peringatan dini sebelum musim tanam
6. 🌾 **Prediksi Hasil Panen (AI)** — Estimasi pendapatan per jenis sayur
7. 👨‍🌾 **Profil Ketahanan Keluarga (AI)** — Rentan, Bertahan, atau Tangguh?

---

### 📋 Menu Navigasi

Gunakan **sidebar di kiri** (☰) untuk memilih halaman.
""")

menu_data = {
    "Halaman": [
        "1. 💵 Pisahkan Uang Kebun & Dapur",
        "2. 🎯 Target Dana Darurat",
        "3. 💰 Sisihkan Keuntungan + AI",
        "4. ⚠️ Simulasi Gagal Panen",
        "5. 🔮 Prediksi Risiko (AI)",
        "6. 🌾 Prediksi Hasil Panen (AI)",
        "7. 👨‍🌾 Profil Ketahanan (AI)",
    ],
    "Keterangan": [
        "Pemisahan kas rumah tangga vs modal kebun",
        "Target dana darurat + cadangan modal tanam ulang",
        "Persentase sisihan + rekomendasi otomatis dari AI",
        "Skenario gagal panen & perbandingan dengan utang",
        "Prediksi risiko berdasarkan musim, sayur, luas lahan",
        "Estimasi kg panen & pendapatan dengan Machine Learning",
        "Pengelompokan ketahanan keluarga: Rentan / Bertahan / Tangguh",
    ],
}

st.table(menu_data)

st.markdown("---")

st.markdown("### 🌶️ Contoh Cepat (Preset)")
st.markdown(
    "Setiap halaman menyediakan **preset Cabai, Kangkung, dan Tomat** "
    "agar tidak bingung mengisi angka dari nol."
)

st.info(
    "**💡 Tips:** Buka halaman yang diinginkan dari menu sidebar di kiri. "
    "Setiap halaman bisa langsung dicoba! Hasil bisa disalin ke WhatsApp."
)

st.markdown("---")
st.caption("© 2025 Ardiansyah Japlani, S.E., MBA · Family Strengthening YBM BRILiaN")
