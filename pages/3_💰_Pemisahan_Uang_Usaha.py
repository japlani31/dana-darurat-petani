import streamlit as st
import plotly.graph_objects as go

st.title("💰 Pemisahan Uang Usaha & Rumah Tangga")

st.markdown("""
Salah satu masalah terbesar petani kecil: **uang usaha tercampur dengan uang rumah tangga**.
Akibatnya, modal usaha habis untuk kebutuhan sehari-hari, dan usaha tidak bisa berkembang.

### Prinsip Dasar: 3 Amplop (Toples)
Pisahkan uang ke dalam **3 wadah terpisah**:
1. 🏠 **Amplop Rumah Tangga** — Untuk kebutuhan sehari-hari
2. 🌱 **Amplop Usaha Tani** — Modal benih, pupuk, perawatan
3. 🏦 **Amplop Tabungan/Dana Darurat** — Jangan disentuh kecuali darurat
""")

st.header("Masukkan Pendapatan Panen Terakhir")

pendapatan_panen = st.number_input(
    "Total Pendapatan dari Panen Terakhir (Rp)",
    value=5_000_000, step=100_000, min_value=0,
)

st.subheader("Atur Pembagian (%)")

col1, col2, col3 = st.columns(3)
with col1:
    pct_rt = st.slider("🏠 Rumah Tangga (%)", 20, 80, 50)
with col2:
    pct_usaha = st.slider("🌱 Usaha Tani (%)", 10, 60, 30)
with col3:
    pct_tabung = 100 - pct_rt - pct_usaha
    st.metric("🏦 Tabungan (%)", f"{pct_tabung}%")

if pct_tabung < 0:
    st.error("Total pembagian melebihi 100%! Kurangi persentase Rumah Tangga atau Usaha Tani.")
else:
    rp_rt = pendapatan_panen * pct_rt / 100
    rp_usaha = pendapatan_panen * pct_usaha / 100
    rp_tabung = pendapatan_panen * pct_tabung / 100

    st.header("Hasil Pembagian")

    c1, c2, c3 = st.columns(3)
    c1.metric("🏠 Rumah Tangga", f"Rp {rp_rt:,.0f}")
    c2.metric("🌱 Usaha Tani", f"Rp {rp_usaha:,.0f}")
    c3.metric("🏦 Tabungan", f"Rp {rp_tabung:,.0f}")

    fig = go.Figure(data=[go.Pie(
        labels=["🏠 Rumah Tangga", "🌱 Usaha Tani", "🏦 Tabungan"],
        values=[rp_rt, rp_usaha, rp_tabung],
        marker_colors=["#e74c3c", "#2ecc71", "#3498db"],
        textinfo="label+percent+value",
        texttemplate="%{label}<br>%{percent}<br>Rp %{value:,.0f}",
    )])
    fig.update_layout(title="Pembagian Keuangan dari Hasil Panen")
    st.plotly_chart(fig, use_container_width=True)

    st.header("Rincian Kebutuhan Rumah Tangga")
    st.markdown("Masukkan rincian pengeluaran bulanan rumah tangga Anda:")

    items = {
        "Beras & Bahan Pokok": 800_000,
        "Lauk Pauk": 500_000,
        "Listrik & Air": 200_000,
        "Gas & Minyak Goreng": 150_000,
        "Jajan Anak & Susu": 300_000,
        "Transportasi": 200_000,
        "Kesehatan": 100_000,
        "Pendidikan Anak": 200_000,
        "Lain-lain": 100_000,
    }

    total_kebutuhan = 0
    edited = {}
    cols = st.columns(3)
    for i, (item, default) in enumerate(items.items()):
        with cols[i % 3]:
            val = st.number_input(item, value=default, step=50_000, min_value=0, key=f"rt_{i}")
            edited[item] = val
            total_kebutuhan += val

    st.metric("Total Kebutuhan Rumah Tangga", f"Rp {total_kebutuhan:,.0f}")

    selisih = rp_rt - total_kebutuhan
    if selisih >= 0:
        st.success(f"✅ Alokasi rumah tangga **cukup**, sisa Rp {selisih:,.0f}")
    else:
        st.error(
            f"❌ Alokasi rumah tangga **kurang** Rp {abs(selisih):,.0f}. "
            f"Pertimbangkan menaikkan persentase atau mengurangi pengeluaran."
        )
