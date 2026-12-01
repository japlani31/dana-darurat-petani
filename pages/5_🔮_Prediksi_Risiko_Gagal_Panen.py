import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import plotly.graph_objects as go


@st.cache_resource
def train_risk_model():
    """Random Forest Classifier: prediksi risiko gagal panen."""
    rng = np.random.default_rng(42)
    n = 600

    jenis_sayur = rng.choice(
        ["Kangkung", "Bayam", "Sawi", "Cabai Rawit", "Tomat", "Terong", "Selada", "Kacang Panjang"],
        n,
    )
    musim = rng.choice(["Hujan", "Kemarau", "Peralihan"], n)
    luas_lahan = rng.uniform(50, 500, n)
    riwayat_hama = rng.choice(["Tidak Ada", "Ringan", "Sedang", "Berat"], n)
    pengalaman = rng.integers(1, 20, n)

    le_sayur = LabelEncoder().fit(["Kangkung", "Bayam", "Sawi", "Cabai Rawit", "Tomat", "Terong", "Selada", "Kacang Panjang"])
    le_musim = LabelEncoder().fit(["Hujan", "Kemarau", "Peralihan"])
    le_hama = LabelEncoder().fit(["Tidak Ada", "Ringan", "Sedang", "Berat"])

    X = np.column_stack([
        le_sayur.transform(jenis_sayur),
        le_musim.transform(musim),
        luas_lahan,
        le_hama.transform(riwayat_hama),
        pengalaman,
    ])

    score_hama = le_hama.transform(riwayat_hama) / 3
    score_musim = np.where(musim == "Hujan", 0.4, np.where(musim == "Peralihan", 0.25, 0.1))
    score_cabai = np.where(np.isin(jenis_sayur, ["Cabai Rawit", "Tomat"]), 0.15, 0.0)
    risk_score = score_hama * 0.4 + score_musim * 0.3 + score_cabai * 0.15 + rng.normal(0, 0.08, n)
    risk_score -= pengalaman * 0.01

    y = np.where(risk_score > 0.45, 2, np.where(risk_score > 0.25, 1, 0))

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model, le_sayur, le_musim, le_hama


RISK_LABELS = {0: "Rendah", 1: "Sedang", 2: "Tinggi"}
RISK_COLORS = {0: "green", 1: "orange", 2: "red"}
RISK_EMOJI = {0: "🟢", 1: "🟡", 2: "🔴"}

st.title("🔮 Prediksi Risiko Gagal Panen (AI)")

st.markdown("""
Model Machine Learning memberikan **peringatan dini** kapan dana cadangan
harus diperbesar sebelum musim tanam berikutnya.
""")

with st.expander("📊 Dari mana data prediksi ini?"):
    st.markdown("""
    Model ini **bukan** menggunakan data dari kebun Anda. Model dilatih dengan
    **600 data simulasi (sintetis)** yang dibuat berdasarkan pola umum pertanian sayur
    di Indonesia:

    - **Faktor risiko**: jenis sayur, musim, luas lahan, riwayat hama, pengalaman bertani
    - **Pola**: Cabai & Tomat lebih berisiko gagal panen; musim hujan meningkatkan risiko hama;
      pengalaman bertani menurunkan risiko
    - **Algoritma**: Random Forest Classifier (100 pohon keputusan)

    Hasil prediksi bersifat **panduan awal**, bukan jaminan. Selalu pertimbangkan
    kondisi nyata di lahan Anda.
    """)

model, le_sayur, le_musim, le_hama = train_risk_model()

st.subheader("Masukkan Kondisi Kebun")

SAYUR_OPTIONS = list(le_sayur.classes_) + ["🥗 Sayur Lainnya"]

c1, c2 = st.columns(2)
with c1:
    sayur_pilihan = st.selectbox("Jenis Sayur", SAYUR_OPTIONS)
    if sayur_pilihan == "🥗 Sayur Lainnya":
        st.caption("Sayur Anda tidak ada di daftar? Pilih sayur yang paling mirip untuk perkiraan risiko.")
        sayur = st.selectbox("Pilih sayur yang paling mirip:", list(le_sayur.classes_), key="sayur_mirip")
    else:
        sayur = sayur_pilihan
    musim = st.selectbox("Musim Saat Ini", le_musim.classes_)
    luas = st.number_input("Luas Lahan (m²)", value=200, min_value=10, max_value=2000, step=10)

with c2:
    hama = st.selectbox("Riwayat Hama Terakhir", le_hama.classes_)
    pengalaman = st.slider("Pengalaman Bertani (tahun)", 1, 30, 5)

X_input = np.array([[
    le_sayur.transform([sayur])[0],
    le_musim.transform([musim])[0],
    luas,
    le_hama.transform([hama])[0],
    pengalaman,
]])

pred = model.predict(X_input)[0]
proba = model.predict_proba(X_input)[0]

st.markdown("---")
st.subheader("Hasil Prediksi")

emoji = RISK_EMOJI[pred]
label = RISK_LABELS[pred]

if pred == 0:
    st.success(f"{emoji} **Risiko Gagal Panen: {label}** — Kondisi cukup aman untuk menanam.")
elif pred == 1:
    st.warning(
        f"{emoji} **Risiko Gagal Panen: {label}** — Perhatikan kondisi cuaca dan hama. "
        f"Perbesar dana cadangan sebelum tanam."
    )
else:
    st.error(
        f"{emoji} **Risiko Gagal Panen: {label}** — Sangat berisiko! "
        f"Pastikan dana darurat sudah cukup 3-6 bulan sebelum memulai tanam."
    )

st.markdown("**Probabilitas per tingkat risiko:**")
prob_cols = st.columns(3)
for i, (level, pct) in enumerate(zip(RISK_LABELS.values(), proba)):
    prob_cols[i].metric(level, f"{pct*100:.0f}%")

st.markdown("---")
st.subheader("Perbandingan Risiko Semua Sayur")

results = []
for s in le_sayur.classes_:
    X_cmp = np.array([[
        le_sayur.transform([s])[0],
        le_musim.transform([musim])[0],
        luas,
        le_hama.transform([hama])[0],
        pengalaman,
    ]])
    p = model.predict_proba(X_cmp)[0]
    results.append({"Sayur": s, "Risiko Tinggi (%)": round(p[2] * 100, 1)})

df = pd.DataFrame(results).sort_values("Risiko Tinggi (%)", ascending=True)

fig = go.Figure(go.Bar(
    x=df["Risiko Tinggi (%)"],
    y=df["Sayur"],
    orientation="h",
    marker_color=["#ef4444" if v > 30 else "#f59e0b" if v > 15 else "#22c55e" for v in df["Risiko Tinggi (%)"]],
))
fig.update_layout(title=f"Risiko Gagal Panen per Sayur (Musim {musim})", xaxis_title="%", height=400)
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("Saran Aksi")
st.markdown("""
- **Risiko Tinggi** → Tunda tanam atau diversifikasi ke sayur risiko rendah
- **Risiko Sedang** → Perbesar dana cadangan + pantau cuaca BMKG
- **Risiko Rendah** → Aman menanam, tetap sisihkan keuntungan untuk dana darurat
""")
