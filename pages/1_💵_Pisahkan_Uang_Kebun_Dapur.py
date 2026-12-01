import streamlit as st
import plotly.graph_objects as go

st.title("💵 Pisahkan Uang Kebun & Uang Dapur")

st.markdown("""
Agar **uang belanja rumah tangga tidak memakan modal tanam** berikutnya,
pisahkan hasil panen menjadi tiga pos utama.
""")

PRESETS = {
    "🌶️ Cabai": {"panen": 6_500_000, "modal": 2_500_000, "dapur": 1_800_000},
    "🥬 Kangkung": {"panen": 2_800_000, "modal": 900_000, "dapur": 1_200_000},
    "🍅 Tomat": {"panen": 5_000_000, "modal": 1_800_000, "dapur": 1_500_000},
}

st.subheader("Pilih Jenis Sayur")

pilihan = st.selectbox(
    "Jenis Sayur",
    list(PRESETS.keys()) + ["🥗 Sayur Lainnya"],
    help="Pilih contoh sayur untuk mengisi angka otomatis, atau pilih 'Sayur Lainnya' untuk mengisi angka sayur Anda sendiri.",
)

if pilihan != "🥗 Sayur Lainnya":
    vals = PRESETS[pilihan]
    default_panen = vals["panen"]
    default_modal = vals["modal"]
    default_dapur = vals["dapur"]
else:
    default_panen = st.session_state.get("p1_panen", 0)
    default_modal = st.session_state.get("p1_modal", 0)
    default_dapur = st.session_state.get("p1_dapur", 0)

st.markdown("---")

panen = st.number_input(
    "Total Pemasukan Sekali Panen (Rp)",
    value=default_panen,
    step=100_000, min_value=0, key="inp_panen",
)
modal = st.number_input(
    "Modal Tanam Ulang — Bibit, Pupuk, Obat (Rp)",
    value=default_modal,
    step=100_000, min_value=0, key="inp_modal",
)
dapur = st.number_input(
    "Kebutuhan Rumah Tangga / Dapur per Bulan (Rp)",
    value=default_dapur,
    step=100_000, min_value=0, key="inp_dapur",
)

untung_bersih = panen - modal
sisa_setelah_dapur = untung_bersih - dapur

st.markdown("---")
st.subheader("Ringkasan Pembagian")

c1, c2 = st.columns(2)
with c1:
    if untung_bersih >= 0:
        st.success(f"**Keuntungan Bersih Panen:** Rp {untung_bersih:,.0f}")
        st.caption("Sudah dikurangi modal tanam ulang")
    else:
        st.error(f"**Kerugian Panen:** Rp {untung_bersih:,.0f}")
        st.caption("Hasil panen belum menutup modal tanam!")

with c2:
    if sisa_setelah_dapur >= 0:
        st.info(f"**Sisa Setelah Belanja Dapur:** Rp {sisa_setelah_dapur:,.0f}")
        st.caption("Bisa untuk tabungan / cadangan")
    else:
        st.warning(f"**Defisit:** Rp {sisa_setelah_dapur:,.0f}")
        st.caption("Perlu penghematan atau dana cadangan")

st.markdown("---")
st.subheader("Gambaran Pembagian Hasil Panen")

sisih_darurat = max(0, int(max(0, untung_bersih) * 0.15))
belanja_dapur_actual = max(0, min(dapur, max(0, panen - modal - sisih_darurat)))
sisa_bebas = max(0, panen - modal - sisih_darurat - belanja_dapur_actual)

labels = ["Modal Kebun", "Belanja Dapur", "Sisih Dana Darurat", "Sisa Kas"]
values = [max(0, modal), belanja_dapur_actual, sisih_darurat, sisa_bebas]
colors = ["#f59e0b", "#3b82f6", "#15803d", "#94a3b8"]

if sum(values) > 0:
    fig = go.Figure(data=[go.Pie(
        labels=labels, values=values,
        marker_colors=colors,
        textinfo="label+percent",
        hole=0.5,
    )])
    fig.update_layout(title="Pembagian Hasil Panen Anda", height=400)
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Masukkan angka pemasukan panen untuk melihat grafik.")

st.session_state["p1_panen"] = panen
st.session_state["p1_modal"] = modal
st.session_state["p1_dapur"] = dapur
st.session_state["untung_bersih"] = untung_bersih

st.markdown("---")
st.page_link("pages/2_🎯_Target_Dana_Darurat.py", label="➡️ Lanjut ke Langkah 2: Target Dana Darurat", icon="🎯")
