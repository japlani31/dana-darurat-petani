import streamlit as st
import numpy as np
from sklearn.linear_model import Ridge


@st.cache_resource
def train_recommendation_model():
    """Ridge Regression: rekomendasi % sisihan ideal berdasarkan profil keluarga."""
    rng = np.random.default_rng(42)
    n = 500
    panen = rng.integers(1_000_000, 10_000_000, n)
    dapur = rng.integers(800_000, 3_000_000, n)
    tanggungan = rng.integers(1, 8, n)
    rasio_sisa = (panen - dapur) / np.maximum(panen, 1)
    ideal_pct = np.clip(10 + rasio_sisa * 20 - tanggungan * 1.2 + rng.normal(0, 2, n), 5, 40)

    X = np.column_stack([panen, dapur, tanggungan, rasio_sisa])
    model = Ridge(alpha=1.0)
    model.fit(X, ideal_pct)
    return model


st.title("💰 Sisihkan Keuntungan Tiap Panen")

st.markdown("""
**Sedikit demi sedikit, asal rutin setiap panen**, agar target dana darurat cepat tercapai.
Langsung pisahkan saat uang panen diterima!
""")

untung_bersih = st.session_state.get("untung_bersih", 4_000_000)
total_target = st.session_state.get("total_target", 7_900_000)
kekurangan = st.session_state.get("kekurangan", 6_400_000)

if "untung_bersih" in st.session_state and "total_target" in st.session_state:
    st.info(
        f"🔗 Tersambung dari Halaman 1 & 2: keuntungan bersih Rp {untung_bersih:,.0f}, "
        f"target dana darurat Rp {total_target:,.0f}, kurang Rp {kekurangan:,.0f}."
    )
else:
    st.caption("💡 Angka di bawah masih contoh. Isi Halaman 1 & 2 dulu agar tersambung otomatis.")

untung = st.number_input(
    "Keuntungan Bersih per Panen (Rp)",
    value=max(0, untung_bersih), step=100_000, min_value=0,
)

st.markdown("---")

st.subheader("🤖 Rekomendasi AI: Persentase Sisihan Ideal")

panen_input = st.session_state.get("p1_panen", 6_500_000)
dapur_input = st.session_state.get("p1_dapur", 1_800_000)
tanggungan = st.number_input("Jumlah Tanggungan Keluarga", value=4, min_value=1, max_value=15)

model = train_recommendation_model()
rasio_sisa = (panen_input - dapur_input) / max(panen_input, 1)
X_pred = np.array([[panen_input, dapur_input, tanggungan, rasio_sisa]])
rekomendasi_pct = float(np.clip(model.predict(X_pred)[0], 5, 40))

st.info(
    f"🤖 **Rekomendasi AI:** Berdasarkan pemasukan Rp {panen_input:,.0f}, "
    f"belanja dapur Rp {dapur_input:,.0f}, dan {tanggungan} tanggungan, "
    f"sebaiknya sisihkan **{rekomendasi_pct:.0f}%** dari keuntungan tiap panen."
)

st.markdown("---")

persen_sisih = st.number_input(
    "Persen Keuntungan yang Disisihkan (%)",
    min_value=1, max_value=100, value=int(round(rekomendasi_pct)), step=1,
    help=f"Rekomendasi AI: {rekomendasi_pct:.0f}%. Silakan ubah sesuai kemampuan keluarga.",
)

sisih_nominal = int(round(max(0, untung) * persen_sisih / 100))

c1, c2 = st.columns(2)
with c1:
    st.metric("Wajib Sisihkan Tiap Panen", f"Rp {sisih_nominal:,.0f}")
    st.caption("Langsung pisahkan saat uang diterima")

with c2:
    if kekurangan <= 0:
        st.metric("Status", "Target Tercapai! 🎉")
        st.caption("Dana darurat sudah penuh")
    elif sisih_nominal > 0:
        est_panen = min(int(np.ceil(kekurangan / sisih_nominal)), 600)
        st.metric("Perkiraan Target Tercapai", f"{est_panen}x Panen")
        st.caption(f"Kurang Rp {kekurangan:,.0f} lagi")
    else:
        st.metric("Perkiraan Target Tercapai", "Belum terhitung")
        st.caption("Keuntungan panen masih Rp 0")

st.markdown("---")

st.subheader("📋 Salin ke WhatsApp")

bulan = st.session_state.get("p2_bulan", 3)
rasio = st.session_state.get("rasio_kesiapan", 0)

wa_text = f"""*Catatan Dana Darurat Keluarga Petani*
Kampung Sayur Karjo · YBM BRILiaN

1. Pemasukan Panen: Rp {panen_input:,.0f}
2. Modal Tanam Ulang: Rp {st.session_state.get('p1_modal', 2_500_000):,.0f}
3. Keuntungan Bersih: Rp {untung:,.0f}
4. Belanja Dapur/Bulan: Rp {dapur_input:,.0f}

*Target Dana Darurat ({bulan} bln + Modal Tanam):* Rp {total_target:,.0f}
*Dana Terkumpul:* Rp {st.session_state.get('p2_terkumpul', 0):,.0f} ({rasio}%)
*Wajib Sisihkan Tiap Panen ({persen_sisih}%):* Rp {sisih_nominal:,.0f}
*Rekomendasi AI:* {rekomendasi_pct:.0f}% dari keuntungan"""

st.code(wa_text, language=None)
st.caption("Salin teks di atas dan kirim ke WhatsApp pribadi atau grup keluarga.")

st.markdown("---")
st.page_link("pages/4_⚠️_Simulasi_Gagal_Panen.py", label="➡️ Lanjut ke Langkah 4: Simulasi Gagal Panen", icon="⚠️")
