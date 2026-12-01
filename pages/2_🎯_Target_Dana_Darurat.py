import streamlit as st

st.title("🎯 Target Dana Darurat & Cadangan Tanam Ulang")

st.markdown("""
Dana darurat menjaga keluarga tetap **bertahan hidup** dan punya **modal memulai lagi**
jika panen gagal total.
""")

PRESETS = {
    "🌶️ Cabai": {"dapur": 1_800_000, "modal": 2_500_000, "terkumpul": 1_500_000},
    "🥬 Kangkung": {"dapur": 1_200_000, "modal": 900_000, "terkumpul": 800_000},
    "🍅 Tomat": {"dapur": 1_500_000, "modal": 1_800_000, "terkumpul": 2_000_000},
}

LANJUTAN = "🔗 Lanjutan dari Halaman 1"
ISI_SENDIRI = "🥗 Sayur Lainnya"
ada_data_h1 = "p1_dapur" in st.session_state

st.subheader("Pilih Sumber Data")
opsi = ([LANJUTAN] if ada_data_h1 else []) + list(PRESETS.keys()) + [ISI_SENDIRI]
pilihan = st.selectbox(
    "Sumber angka",
    opsi,
    help="Lanjutan: pakai angka dapur & modal dari Halaman 1. Contoh: isi otomatis. Sayur Lainnya: ketik angka sendiri.",
    key="select_preset2",
)
if not ada_data_h1:
    st.caption("💡 Isi Halaman 1 dulu agar angka dapur & modal otomatis tersambung ke sini.")

if pilihan == LANJUTAN:
    d_dapur = st.session_state["p1_dapur"]
    d_modal = st.session_state["p1_modal"]
    d_terkumpul = st.session_state.get("p2_terkumpul", 0)
    st.info(f"Memakai data Halaman 1: dapur Rp {d_dapur:,.0f}/bulan, modal tanam Rp {d_modal:,.0f}.")
elif pilihan == ISI_SENDIRI:
    d_dapur = st.session_state.get("p2_dapur", 0)
    d_modal = st.session_state.get("p2_modal", 0)
    d_terkumpul = st.session_state.get("p2_terkumpul", 0)
else:
    d_dapur = PRESETS[pilihan]["dapur"]
    d_modal = PRESETS[pilihan]["modal"]
    d_terkumpul = PRESETS[pilihan]["terkumpul"]

st.markdown("---")

dapur = st.number_input(
    "Kebutuhan Rumah Tangga per Bulan (Rp)",
    value=d_dapur, step=100_000, min_value=0,
)
modal = st.number_input(
    "Modal Tanam Ulang Sekali Siklus (Rp)",
    value=d_modal, step=100_000, min_value=0,
)

st.subheader("Lama Bertahan Jika Gagal Panen")
bulan = st.number_input(
    "Target bulan bertahan (bebas isi)",
    value=st.session_state.get("p2_bulan", 3),
    min_value=1, max_value=24, step=1,
    help="Contoh umum: 3, 4, atau 6 bulan. Silakan isi sesuai kebutuhan keluarga.",
)

terkumpul = st.number_input(
    "Dana Darurat yang Sudah Terkumpul Sekarang (Rp)",
    value=d_terkumpul,
    step=100_000, min_value=0,
)

darurat_hidup = dapur * bulan
cadangan_tanam = modal
total_target = darurat_hidup + cadangan_tanam
rasio = min(100, round((terkumpul / total_target) * 100)) if total_target > 0 else 0
kekurangan = max(0, total_target - terkumpul)

st.markdown("---")
st.subheader("Rincian Target")

st.markdown(f"""
| Komponen | Jumlah |
|----------|--------|
| Dana Hidup Keluarga ({bulan} bulan) | **Rp {darurat_hidup:,.0f}** |
| Cadangan Modal Tanam Ulang (1x) | **Rp {cadangan_tanam:,.0f}** |
| **Total Target Dana Darurat Ideal** | **Rp {total_target:,.0f}** |
""")

st.markdown("---")
st.subheader("Status Kesiapan")

st.progress(rasio / 100, text=f"{rasio}% dari target")

if rasio < 30:
    st.error(
        f"🔴 **Belum Aman** — Dana darurat masih tipis. "
        f"Mulai sisihkan sebagian untung tiap panen agar tidak berutang jika gagal panen."
    )
elif rasio < 80:
    st.warning(
        f"🟡 **Mulai Terbentuk** — Sudah ada pegangan awal! "
        f"Terus sisihkan secara rutin hingga mencapai 100% target aman."
    )
else:
    st.success(
        f"🟢 **Siap Hadapi Risiko** — Ketahanan ekonomi keluarga dan modal tanam ulang "
        f"sudah kuat menghadapi risiko gagal panen."
    )

st.session_state["p2_dapur"] = dapur
st.session_state["p2_modal"] = modal
st.session_state["p2_terkumpul"] = terkumpul
st.session_state["p2_bulan"] = bulan
st.session_state["total_target"] = total_target
st.session_state["kekurangan"] = kekurangan
st.session_state["rasio_kesiapan"] = rasio

st.markdown("---")
st.page_link("pages/3_💰_Sisihkan_Keuntungan.py", label="➡️ Lanjut ke Langkah 3: Sisihkan Keuntungan", icon="💰")
