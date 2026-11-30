import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score

st.title("🌾 Prediksi Hasil Panen dengan Machine Learning")

st.markdown("""
Halaman ini menggunakan **model Machine Learning (Random Forest)** yang dilatih
dari data sintetis panen sayur untuk memprediksi estimasi hasil panen dan
pendapatan berdasarkan kondisi lahan Anda.
""")

# --- Data Sintetis ---
JENIS_SAYUR = {
    "Kangkung": {"harga_kg": 5_000, "yield_base": 1.5, "siklus_hari": 25},
    "Bayam": {"harga_kg": 8_000, "yield_base": 1.2, "siklus_hari": 30},
    "Sawi": {"harga_kg": 7_000, "yield_base": 1.8, "siklus_hari": 35},
    "Cabai Rawit": {"harga_kg": 40_000, "yield_base": 0.8, "siklus_hari": 90},
    "Tomat": {"harga_kg": 12_000, "yield_base": 2.0, "siklus_hari": 70},
    "Terong": {"harga_kg": 10_000, "yield_base": 2.5, "siklus_hari": 60},
    "Selada": {"harga_kg": 15_000, "yield_base": 1.0, "siklus_hari": 30},
    "Kacang Panjang": {"harga_kg": 10_000, "yield_base": 1.5, "siklus_hari": 55},
}

MUSIM = {"Hujan (Nov-Mar)": 1.1, "Kemarau (Apr-Okt)": 0.85, "Pancaroba": 0.95}
PUPUK = {"Tanpa Pupuk": 0.6, "Pupuk Organik": 1.0, "Pupuk Kimia": 1.15, "Campuran": 1.1}

@st.cache_data
def generate_training_data(n=500):
    rng = np.random.default_rng(42)
    records = []
    sayur_list = list(JENIS_SAYUR.keys())
    musim_list = list(MUSIM.keys())
    pupuk_list = list(PUPUK.keys())

    for _ in range(n):
        sayur = rng.choice(sayur_list)
        info = JENIS_SAYUR[sayur]
        luas = rng.uniform(50, 1000)
        musim = rng.choice(musim_list)
        pupuk = rng.choice(pupuk_list)
        pengalaman = rng.integers(1, 20)

        base = info["yield_base"] * luas / 100
        faktor_musim = MUSIM[musim]
        faktor_pupuk = PUPUK[pupuk]
        faktor_pengalaman = 1 + 0.02 * min(pengalaman, 10)
        noise = rng.normal(1.0, 0.15)

        hasil_kg = max(0, base * faktor_musim * faktor_pupuk * faktor_pengalaman * noise)
        pendapatan = hasil_kg * info["harga_kg"]

        records.append({
            "sayur_idx": sayur_list.index(sayur),
            "luas_m2": luas,
            "musim_idx": musim_list.index(musim),
            "pupuk_idx": pupuk_list.index(pupuk),
            "pengalaman_tahun": pengalaman,
            "hasil_kg": round(hasil_kg, 1),
            "pendapatan": round(pendapatan),
            "sayur": sayur,
            "musim": musim,
            "pupuk": pupuk,
        })

    return pd.DataFrame(records)

@st.cache_resource
def train_model(df):
    features = ["sayur_idx", "luas_m2", "musim_idx", "pupuk_idx", "pengalaman_tahun"]
    X = df[features].values
    y = df["hasil_kg"].values
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    scores = cross_val_score(model, X, y, cv=5, scoring="r2")
    return model, scores.mean()

df = generate_training_data()
model, r2 = train_model(df)

st.success(f"Model terlatih dengan akurasi R² = **{r2:.2f}** (dari data sintetis 500 sampel)")

st.header("Masukkan Kondisi Lahan Anda")

col1, col2 = st.columns(2)
with col1:
    sayur = st.selectbox("Jenis Sayur", list(JENIS_SAYUR.keys()))
    luas = st.number_input("Luas Lahan (m²)", value=200, min_value=10, max_value=5000, step=10)
    pengalaman = st.number_input("Pengalaman Bertani (tahun)", value=5, min_value=1, max_value=30)
with col2:
    musim = st.selectbox("Musim Saat Ini", list(MUSIM.keys()))
    pupuk = st.selectbox("Jenis Pupuk", list(PUPUK.keys()))

sayur_list = list(JENIS_SAYUR.keys())
musim_list = list(MUSIM.keys())
pupuk_list = list(PUPUK.keys())

X_input = np.array([[
    sayur_list.index(sayur),
    luas,
    musim_list.index(musim),
    pupuk_list.index(pupuk),
    pengalaman,
]])

pred_kg = max(0, model.predict(X_input)[0])
info = JENIS_SAYUR[sayur]
pred_pendapatan = pred_kg * info["harga_kg"]
siklus = info["siklus_hari"]
panen_per_tahun = int(365 / siklus)
pendapatan_tahunan = pred_pendapatan * panen_per_tahun

st.header("Hasil Prediksi")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Prediksi Hasil", f"{pred_kg:.1f} kg")
c2.metric("Pendapatan/Panen", f"Rp {pred_pendapatan:,.0f}")
c3.metric("Siklus Panen", f"{siklus} hari")
c4.metric("Estimasi/Tahun", f"Rp {pendapatan_tahunan:,.0f}")

st.markdown(f"""
> **Catatan:** Harga {sayur} diasumsikan **Rp {info['harga_kg']:,}/kg** (harga rata-rata).
> Dengan siklus panen **{siklus} hari**, bisa panen **~{panen_per_tahun}x/tahun**.
""")

st.header("Perbandingan Potensi Sayuran")

comparison = []
for s, info_s in JENIS_SAYUR.items():
    X_cmp = np.array([[
        sayur_list.index(s), luas,
        musim_list.index(musim), pupuk_list.index(pupuk), pengalaman,
    ]])
    kg = max(0, model.predict(X_cmp)[0])
    comparison.append({
        "Sayur": s,
        "Prediksi (kg)": round(kg, 1),
        "Harga/kg": f"Rp {info_s['harga_kg']:,}",
        "Pendapatan/Panen": f"Rp {kg * info_s['harga_kg']:,.0f}",
        "Siklus (hari)": info_s["siklus_hari"],
    })

df_cmp = pd.DataFrame(comparison)
st.dataframe(df_cmp, use_container_width=True, hide_index=True)

fig = px.bar(
    df_cmp, x="Sayur", y="Prediksi (kg)",
    title=f"Perbandingan Hasil Panen (Lahan {luas} m², {musim})",
    color="Sayur",
)
st.plotly_chart(fig, use_container_width=True)
