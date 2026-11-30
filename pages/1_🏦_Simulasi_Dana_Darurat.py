import streamlit as st
import numpy as np
import plotly.graph_objects as go

st.title("🏦 Simulasi Dana Darurat Keluarga Petani")

st.markdown("""
Dana darurat adalah uang cadangan yang disiapkan untuk **keadaan tidak terduga**:
sakit, gagal panen, bencana, atau kebutuhan mendesak lainnya.

**Aturan umum:** Siapkan dana darurat sebesar **3–6 bulan pengeluaran** keluarga.
""")

st.header("1. Masukkan Data Keluarga")

col1, col2 = st.columns(2)
with col1:
    pendapatan = st.number_input(
        "Pendapatan Bulanan (Rp)", value=3_000_000, step=100_000, min_value=0
    )
    pengeluaran = st.number_input(
        "Pengeluaran Bulanan (Rp)", value=2_500_000, step=100_000, min_value=0
    )
with col2:
    target_bulan = st.slider(
        "Target Dana Darurat (bulan pengeluaran)", 3, 12, 6
    )
    persen_tabung = st.slider(
        "Persentase Pendapatan untuk Ditabung (%)", 5, 50, 10
    )

target_dana = pengeluaran * target_bulan
tabungan_bulanan = pendapatan * persen_tabung / 100
sisa_bulanan = pendapatan - pengeluaran

st.header("2. Hasil Perhitungan")

c1, c2, c3 = st.columns(3)
c1.metric("Target Dana Darurat", f"Rp {target_dana:,.0f}")
c2.metric("Tabungan per Bulan", f"Rp {tabungan_bulanan:,.0f}")

if tabungan_bulanan > 0:
    bulan_tercapai = min(int(np.ceil(target_dana / tabungan_bulanan)), 600)
    c3.metric("Waktu Mencapai Target", f"{bulan_tercapai} bulan")
else:
    bulan_tercapai = 0
    c3.metric("Waktu Mencapai Target", "∞ (tidak menabung)")

if sisa_bulanan < 0:
    st.error(
        f"⚠️ Pengeluaran lebih besar dari pendapatan! "
        f"Defisit Rp {abs(sisa_bulanan):,.0f}/bulan. "
        f"Perlu mengurangi pengeluaran atau menambah pendapatan."
    )
elif tabungan_bulanan > sisa_bulanan:
    st.warning(
        f"Target tabungan Rp {tabungan_bulanan:,.0f} melebihi sisa pendapatan "
        f"Rp {sisa_bulanan:,.0f}. Sesuaikan persentase tabungan."
    )

st.header("3. Grafik Pertumbuhan Dana Darurat")

if tabungan_bulanan > 0 and bulan_tercapai > 0:
    bulan_range = list(range(0, bulan_tercapai + 2))
    saldo = [min(tabungan_bulanan * b, target_dana) for b in bulan_range]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=bulan_range, y=saldo,
        mode="lines+markers", name="Saldo Tabungan",
        line=dict(color="#2ecc71", width=3),
    ))
    fig.add_hline(
        y=target_dana, line_dash="dash",
        annotation_text=f"Target: Rp {target_dana:,.0f}",
    )
    fig.update_layout(
        title="Pertumbuhan Dana Darurat",
        xaxis_title="Bulan ke-",
        yaxis_title="Saldo (Rp)",
    )
    st.plotly_chart(fig, use_container_width=True)

st.header("4. Tips Menabung untuk Petani")
st.markdown("""
- **Sisihkan di awal**, bukan sisa akhir bulan — *"bayar diri sendiri dulu"*
- Simpan di tempat yang **tidak mudah diambil** (celengan terpisah, rekening tabungan)
- Mulai dari **kecil**: Rp 5.000–10.000/hari sudah bisa terkumpul Rp 150.000–300.000/bulan
- Manfaatkan **musim panen raya** untuk menabung lebih banyak
- Catat setiap pemasukan dan pengeluaran di **buku kas sederhana**
""")
