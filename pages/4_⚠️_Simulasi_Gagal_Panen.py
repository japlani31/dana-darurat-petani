import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.title("⚠️ Simulasi Gagal Panen")

st.markdown("""
Gagal panen bisa terjadi kapan saja: hama, banjir, kekeringan, atau harga jatuh.
Simulasi ini menunjukkan **berapa lama dana darurat bisa bertahan** jika pendapatan
berhenti total atau turun drastis.
""")

st.header("1. Data Keuangan Keluarga")

col1, col2 = st.columns(2)
with col1:
    dana_darurat = st.number_input(
        "Dana Darurat Saat Ini (Rp)", value=5_000_000, step=500_000, min_value=0
    )
    pengeluaran_bulanan = st.number_input(
        "Pengeluaran Bulanan (Rp)", value=2_500_000, step=100_000, min_value=100_000
    )
with col2:
    pendapatan_normal = st.number_input(
        "Pendapatan Normal/Bulan (Rp)", value=3_000_000, step=100_000, min_value=0
    )
    pendapatan_sampingan = st.number_input(
        "Pendapatan Sampingan saat Gagal Panen (Rp)", value=500_000, step=100_000, min_value=0
    )

st.header("2. Skenario Gagal Panen")

skenario = st.selectbox("Pilih Skenario", [
    "Gagal Panen Total (0% pendapatan tani)",
    "Gagal Panen Sebagian (50% pendapatan tani)",
    "Harga Jatuh (pendapatan tani 30%)",
])

if "Total" in skenario:
    pct_income = 0
elif "Sebagian" in skenario:
    pct_income = 50
else:
    pct_income = 30

pendapatan_krisis = pendapatan_normal * pct_income / 100 + pendapatan_sampingan
defisit = pengeluaran_bulanan - pendapatan_krisis

st.header("3. Hasil Simulasi")

c1, c2, c3 = st.columns(3)
c1.metric("Pendapatan saat Krisis", f"Rp {pendapatan_krisis:,.0f}")
c2.metric("Defisit per Bulan", f"Rp {max(0, defisit):,.0f}")

if defisit <= 0:
    c3.metric("Dana Darurat Bertahan", "∞ (tidak defisit)")
    st.success("Pendapatan saat krisis masih cukup menutupi pengeluaran!")
else:
    bulan_bertahan = dana_darurat / defisit
    c3.metric("Dana Darurat Bertahan", f"{bulan_bertahan:.1f} bulan")

    if bulan_bertahan < 3:
        st.error(
            f"🚨 Dana darurat hanya bertahan **{bulan_bertahan:.1f} bulan** — "
            f"sangat rawan! Target minimal 3 bulan."
        )
    elif bulan_bertahan < 6:
        st.warning(
            f"⚠️ Dana darurat bertahan **{bulan_bertahan:.1f} bulan** — "
            f"cukup tapi perlu ditingkatkan ke 6 bulan."
        )
    else:
        st.success(
            f"✅ Dana darurat bertahan **{bulan_bertahan:.1f} bulan** — aman!"
        )

    max_bulan = min(int(np.ceil(bulan_bertahan)) + 3, 120)
    bulan_range = list(range(0, max_bulan + 1))
    saldo = [max(0, dana_darurat - defisit * b) for b in bulan_range]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=bulan_range, y=saldo,
        mode="lines+markers", name="Saldo Dana Darurat",
        line=dict(color="#e74c3c", width=3),
        fill="tozeroy", fillcolor="rgba(231,76,60,0.1)",
    ))
    fig.add_hline(y=0, line_dash="dash", line_color="black")
    fig.update_layout(
        title=f"Simulasi: {skenario}",
        xaxis_title="Bulan ke-",
        yaxis_title="Saldo Dana Darurat (Rp)",
    )
    st.plotly_chart(fig, use_container_width=True)

st.header("4. Perbandingan 3 Skenario")

scenarios = [
    ("Gagal Total", 0),
    ("Gagal Sebagian (50%)", 50),
    ("Harga Jatuh (30%)", 30),
]

fig2 = go.Figure()
for name, pct in scenarios:
    inc = pendapatan_normal * pct / 100 + pendapatan_sampingan
    deficit = pengeluaran_bulanan - inc
    if deficit <= 0:
        continue
    months = min(int(np.ceil(dana_darurat / deficit)) + 2, 120)
    b_range = list(range(0, months + 1))
    saldo = [max(0, dana_darurat - deficit * b) for b in b_range]
    fig2.add_trace(go.Scatter(x=b_range, y=saldo, mode="lines", name=name))

fig2.add_hline(y=0, line_dash="dash", line_color="black")
fig2.update_layout(
    title="Perbandingan Ketahanan Dana Darurat",
    xaxis_title="Bulan ke-",
    yaxis_title="Saldo (Rp)",
)
st.plotly_chart(fig2, use_container_width=True)

st.header("5. Strategi Menghadapi Gagal Panen")
st.markdown("""
1. **Diversifikasi tanaman** — Jangan hanya tanam satu jenis sayur
2. **Cari pendapatan sampingan** — Beternak ayam, buruh, kerajinan
3. **Tabungan rutin** — Sisihkan 10% setiap panen untuk dana darurat
4. **Asuransi pertanian** — Pertimbangkan program AUTP (Asuransi Usaha Tani Padi/Hortikultura)
5. **Kelompok tani** — Bergabung untuk akses modal dan bantuan bersama
6. **Catat keuangan** — Ketahui posisi keuangan keluarga secara pasti
""")
