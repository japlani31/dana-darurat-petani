import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.title("⚠️ Simulasi: Jika Panen Gagal Bulan Ini")

st.markdown("""
Bandingkan ketahanan keluarga dengan **dana darurat sendiri** vs. **memaksakan berutang**.
""")

PRESETS = {
    "🌶️ Cabai": {"terkumpul": 1_500_000, "dapur": 1_800_000, "modal": 2_500_000},
    "🥬 Kangkung": {"terkumpul": 800_000, "dapur": 1_200_000, "modal": 900_000},
    "🍅 Tomat": {"terkumpul": 2_000_000, "dapur": 1_500_000, "modal": 1_800_000},
}

LANJUTAN = "🔗 Lanjutan dari Halaman 2"
ISI_SENDIRI = "🥗 Sayur Lainnya"
ada_data_h2 = "p2_dapur" in st.session_state

st.subheader("Pilih Sumber Data")
pilihan4 = st.selectbox(
    "Sumber angka",
    ([LANJUTAN] if ada_data_h2 else []) + list(PRESETS.keys()) + [ISI_SENDIRI],
    help="Lanjutan: pakai dana terkumpul, dapur & modal dari Halaman 2. Contoh: isi otomatis. Sayur Lainnya: ketik angka sendiri.",
    key="select_preset4",
)
if not ada_data_h2:
    st.caption("💡 Isi Halaman 1 & 2 dulu agar angka otomatis tersambung ke sini.")

if pilihan4 == LANJUTAN:
    d = {k: st.session_state.get(f"p2_{k}", 0) for k in ("terkumpul", "dapur", "modal")}
    st.info(f"Memakai data Halaman 2: dana terkumpul Rp {d['terkumpul']:,.0f}, dapur Rp {d['dapur']:,.0f}/bulan, modal Rp {d['modal']:,.0f}.")
elif pilihan4 == ISI_SENDIRI:
    d = {k: st.session_state.get(f"p4_{k}", 0) for k in ("terkumpul", "dapur", "modal")}
else:
    d = PRESETS[pilihan4]

st.markdown("---")

terkumpul = st.number_input(
    "Dana Darurat Saat Ini (Rp)",
    value=d["terkumpul"], step=500_000, min_value=0,
)
dapur = st.number_input(
    "Kebutuhan Dapur per Bulan (Rp)",
    value=max(100_000, d["dapur"]), step=100_000, min_value=100_000,
)
modal = st.number_input(
    "Modal Tanam Ulang (Rp)",
    value=d["modal"], step=100_000, min_value=0,
)
st.session_state["p4_terkumpul"] = terkumpul
st.session_state["p4_dapur"] = dapur
st.session_state["p4_modal"] = modal

bulan_target = st.session_state.get("p2_bulan", 3)
total_target = dapur * bulan_target + modal
kekurangan = max(0, total_target - terkumpul)

st.markdown("---")

st.subheader("Perbandingan: Dana Sendiri vs. Berutang")

c1, c2 = st.columns(2)

with c1:
    st.markdown("#### ✅ Pakai Dana Darurat Sendiri")
    bulan_bertahan = terkumpul / dapur if dapur > 0 else 0
    st.metric("Dapur Aman", f"{bulan_bertahan:.1f} bulan")

    sisa_setelah_modal = terkumpul - modal
    if modal == 0 and terkumpul == 0:
        st.caption("Isi data untuk melihat simulasi.")
    elif sisa_setelah_modal >= 0:
        st.success(f"Modal tanam tercukupi, sisa Rp {sisa_setelah_modal:,.0f} untuk dapur.")
    else:
        st.warning("Dana belum cukup menutup modal tanam ulang sekaligus biaya dapur.")

    st.info("**Beban Bunga: Rp 0** — Tenang tanpa utang!")

with c2:
    st.markdown("#### ⚠️ Jika Terpaksa Berutang")
    st.metric("Pinjam", f"Rp {kekurangan:,.0f}")

    bunga_3bln = int(round(kekurangan * 0.10 * 3))
    st.error(
        f"Jika bunga pinjaman 10%/bulan selama 3 bulan:\n\n"
        f"**Tambahan Rugi Bunga: Rp {bunga_3bln:,.0f}**"
    )

st.markdown("---")
st.subheader("Grafik: Dana Darurat Menyusut Tiap Bulan")

scenarios = [
    ("Gagal Total (0%)", 0),
    ("Gagal Sebagian (50%)", 50),
    ("Harga Jatuh (30%)", 30),
]

pendapatan_sampingan = st.number_input(
    "Pendapatan Sampingan saat Gagal Panen (Rp)", value=500_000, step=100_000, min_value=0,
)

fig = go.Figure()
for name, pct in scenarios:
    pendapatan_krisis = st.session_state.get("p1_panen", 6_500_000) * pct / 100 / bulan_target + pendapatan_sampingan
    deficit = dapur - pendapatan_krisis
    if deficit <= 0:
        continue
    months = min(int(np.ceil(terkumpul / deficit)) + 2, 120)
    b_range = list(range(0, months + 1))
    saldo = [max(0, terkumpul - deficit * b) for b in b_range]
    fig.add_trace(go.Scatter(x=b_range, y=saldo, mode="lines", name=name))

fig.add_hline(y=0, line_dash="dash", line_color="black")
fig.update_layout(
    title="Perbandingan Ketahanan Dana Darurat",
    xaxis_title="Bulan ke-",
    yaxis_title="Saldo Dana Darurat (Rp)",
    height=400,
)
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.page_link("pages/5_🔮_Prediksi_Risiko_Gagal_Panen.py", label="➡️ Lanjut ke Langkah 5: Prediksi Risiko Gagal Panen", icon="🔮")
