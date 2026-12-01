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

st.subheader("Contoh Cepat")
cols = st.columns(len(PRESETS))
for i, (name, vals) in enumerate(PRESETS.items()):
    if cols[i].button(name, use_container_width=True, key=f"preset2_{i}"):
        st.session_state["p2_dapur"] = vals["dapur"]
        st.session_state["p2_modal"] = vals["modal"]
        st.session_state["p2_terkumpul"] = vals["terkumpul"]
        st.rerun()

st.markdown("---")

dapur = st.number_input(
    "Kebutuhan Rumah Tangga per Bulan (Rp)",
    value=st.session_state.get("p2_dapur", st.session_state.get("p1_dapur", 1_800_000)),
    step=100_000, min_value=0,
)
modal = st.number_input(
    "Modal Tanam Ulang Sekali Siklus (Rp)",
    value=st.session_state.get("p2_modal", st.session_state.get("p1_modal", 2_500_000)),
    step=100_000, min_value=0,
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
    value=st.session_state.get("p2_terkumpul", 1_500_000),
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
