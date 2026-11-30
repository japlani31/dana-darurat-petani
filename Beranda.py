import streamlit as st

st.set_page_config(
    page_title="Dana Darurat Keluarga Petani",
    page_icon="🌱",
    layout="wide",
)

st.title("🌱 Dana Darurat Keluarga Petani")
st.subheader("Simulasi & Prediksi Keuangan untuk Keluarga Petani Sayur")

st.markdown("""
---
**Program:** Family Strengthening YBM BRILiaN — Kampung Sayur Karjo

**Pemateri:** Ardiansyah Japlani, S.E., MBA

**Sasaran:** Ibu-ibu Kampung Sayur Karjo, Metro Utara, Kota Metro

---

### 🎯 Tujuan Aplikasi

Aplikasi ini membantu keluarga petani sayur untuk:

1. **Menghitung Dana Darurat** — Berapa yang harus disisihkan setiap bulan agar
   memiliki cadangan untuk 3–6 bulan pengeluaran
2. **Memprediksi Hasil Panen** — Estimasi pendapatan berdasarkan jenis sayur,
   luas lahan, dan musim menggunakan Machine Learning
3. **Memisahkan Uang Usaha & Rumah Tangga** — Kalkulator pembagian keuangan
   agar usaha tani tidak tercampur dengan kebutuhan rumah tangga
4. **Simulasi Gagal Panen** — Melihat skenario terburuk dan berapa lama
   dana darurat bisa bertahan

---

### 📋 Menu Navigasi
""")

menu_data = {
    "Halaman": [
        "🏦 Simulasi Dana Darurat",
        "🌾 Prediksi Hasil Panen (ML)",
        "💰 Pemisahan Uang Usaha",
        "⚠️ Simulasi Gagal Panen",
    ],
    "Keterangan": [
        "Hitung target dana darurat & rencana menabung bulanan",
        "Prediksi pendapatan panen dengan model Machine Learning",
        "Pisahkan keuangan usaha tani dari kebutuhan rumah tangga",
        "Simulasi skenario gagal panen & ketahanan dana darurat",
    ],
}

st.table(menu_data)

st.info("""
**💡 Tips:** Gunakan menu di sebelah kiri (sidebar) untuk berpindah antar halaman.
Setiap halaman memiliki simulasi interaktif yang bisa langsung dicoba!
""")

st.markdown("---")
st.caption("© 2024 Ardiansyah Japlani, S.E., MBA · Family Strengthening YBM BRILiaN")
