import streamlit as st
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import plotly.express as px

st.title("👨‍🌾 Profil Ketahanan Keluarga (AI Clustering)")

st.markdown("""
Model **K-Means Clustering** mengelompokkan keluarga petani berdasarkan kondisi ekonomi
menjadi 3 profil: **Rentan**, **Bertahan**, dan **Tangguh** — dengan saran pendampingan
dari YBM BRILiaN yang sesuai.
""")

with st.expander("📊 Dari mana data profiling ini?"):
    st.markdown("""
    Model ini dilatih dengan **400 data simulasi (sintetis)** yang menggambarkan
    variasi kondisi ekonomi keluarga petani:

    - **Data yang digunakan**: pendapatan per panen, pengeluaran rumah tangga,
      dana darurat terkumpul, jumlah tanggungan, luas lahan, jumlah jenis sayur
    - **Algoritma**: K-Means Clustering (3 kelompok), data dinormalisasi dengan StandardScaler
    - **Pengelompokan**: berdasarkan kombinasi semua faktor di atas, terutama
      besarnya dana darurat dan rasio pendapatan vs pengeluaran

    Data ini **bukan** data keluarga petani sesungguhnya, melainkan simulasi
    untuk memberi gambaran umum posisi ketahanan ekonomi keluarga.
    """)


@st.cache_resource
def build_clustering_model():
    rng = np.random.default_rng(42)
    n = 400

    pendapatan = rng.integers(1_000_000, 10_000_000, n).astype(float)
    pengeluaran = rng.integers(800_000, 5_000_000, n).astype(float)
    dana_darurat = rng.integers(0, 8_000_000, n).astype(float)
    tanggungan = rng.integers(1, 8, n).astype(float)
    luas_lahan = rng.uniform(50, 500, n)
    diversifikasi = rng.integers(1, 5, n).astype(float)

    X_raw = np.column_stack([
        pendapatan, pengeluaran, dana_darurat, tanggungan, luas_lahan, diversifikasi,
    ])

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_raw)

    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    kmeans.fit(X_scaled)

    centers = scaler.inverse_transform(kmeans.cluster_centers_)
    dana_means = centers[:, 2]
    order = np.argsort(dana_means)
    label_map = {order[0]: 0, order[1]: 1, order[2]: 2}

    return kmeans, scaler, label_map


PROFIL = {
    0: {
        "nama": "🔴 Rentan",
        "color": "#ef4444",
        "deskripsi": "Belum punya cadangan cukup. Jika panen gagal, keluarga langsung terancam.",
        "saran": [
            "Prioritas utama: mulai sisihkan minimal 5% dari tiap panen",
            "Ikuti program pendampingan literasi keuangan YBM BRILiaN",
            "Kurangi pembelian pupuk impor, gunakan pupuk organik mandiri",
            "Pertimbangkan diversifikasi ke sayur berumur pendek (kangkung/bayam)",
        ],
    },
    1: {
        "nama": "🟡 Bertahan",
        "color": "#f59e0b",
        "deskripsi": "Punya cadangan awal, tapi belum cukup kuat menghadapi gagal panen besar.",
        "saran": [
            "Naikkan persentase sisihan ke 15-20% dari keuntungan",
            "Ikuti pelatihan manajemen risiko pertanian YBM BRILiaN",
            "Diversifikasi ke 2-3 jenis sayur untuk sebaran risiko",
            "Mulai pencatatan keuangan sederhana tiap panen",
        ],
    },
    2: {
        "nama": "🟢 Tangguh",
        "color": "#22c55e",
        "deskripsi": "Dana darurat cukup dan ekonomi keluarga siap menghadapi risiko.",
        "saran": [
            "Pertahankan kebiasaan menyisihkan dan catat perkembangan",
            "Bantu tetangga sesama petani yang masih Rentan",
            "Pertimbangkan ekspansi lahan atau investasi alat pertanian",
            "Jadi mentor di kelompok tani Kampung Sayur Karjo",
        ],
    },
}

kmeans, scaler, label_map = build_clustering_model()

st.subheader("Masukkan Data Keluarga")

c1, c2 = st.columns(2)
with c1:
    pendapatan = st.number_input(
        "Pendapatan per Panen (Rp)",
        value=st.session_state.get("p1_panen", 6_500_000),
        step=500_000, min_value=0,
    )
    pengeluaran = st.number_input(
        "Pengeluaran Rumah Tangga/Bulan (Rp)",
        value=st.session_state.get("p1_dapur", 1_800_000),
        step=100_000, min_value=0,
    )
    dana_darurat = st.number_input(
        "Dana Darurat Terkumpul (Rp)",
        value=st.session_state.get("p2_terkumpul", 1_500_000),
        step=500_000, min_value=0,
    )

with c2:
    tanggungan = st.number_input("Jumlah Tanggungan", value=4, min_value=1, max_value=15)
    luas_lahan = st.number_input("Luas Lahan (m²)", value=200, min_value=10, max_value=2000, step=10)
    diversifikasi = st.slider("Jumlah Jenis Sayur yang Ditanam", 1, 5, 2)

X_user = np.array([[pendapatan, pengeluaran, dana_darurat, tanggungan, luas_lahan, diversifikasi]])
X_user_scaled = scaler.transform(X_user)
raw_cluster = kmeans.predict(X_user_scaled)[0]
cluster = label_map[raw_cluster]

profil = PROFIL[cluster]

st.markdown("---")
st.subheader("Hasil Profiling")

if cluster == 0:
    st.error(f"**{profil['nama']}**\n\n{profil['deskripsi']}")
elif cluster == 1:
    st.warning(f"**{profil['nama']}**\n\n{profil['deskripsi']}")
else:
    st.success(f"**{profil['nama']}**\n\n{profil['deskripsi']}")

st.markdown("---")
st.subheader("Saran Pendampingan YBM BRILiaN")
for s in profil["saran"]:
    st.markdown(f"- {s}")

st.markdown("---")
st.subheader("Posisi Anda di Antara Keluarga Petani Lainnya")

rng = np.random.default_rng(42)
n_sample = 200
sample_data = np.column_stack([
    rng.integers(1_000_000, 10_000_000, n_sample),
    rng.integers(800_000, 5_000_000, n_sample),
    rng.integers(0, 8_000_000, n_sample),
    rng.integers(1, 8, n_sample),
    rng.uniform(50, 500, n_sample),
    rng.integers(1, 5, n_sample),
])

sample_scaled = scaler.transform(sample_data)
sample_clusters = kmeans.predict(sample_scaled)
mapped = np.array([label_map[c] for c in sample_clusters])

df_viz = pd.DataFrame({
    "Pendapatan/Panen (Rp)": sample_data[:, 0],
    "Dana Darurat (Rp)": sample_data[:, 2],
    "Profil": [PROFIL[m]["nama"] for m in mapped],
})

df_user = pd.DataFrame({
    "Pendapatan/Panen (Rp)": [pendapatan],
    "Dana Darurat (Rp)": [dana_darurat],
    "Profil": ["⭐ Anda"],
})

fig = px.scatter(
    df_viz,
    x="Pendapatan/Panen (Rp)", y="Dana Darurat (Rp)",
    color="Profil",
    color_discrete_map={
        PROFIL[0]["nama"]: PROFIL[0]["color"],
        PROFIL[1]["nama"]: PROFIL[1]["color"],
        PROFIL[2]["nama"]: PROFIL[2]["color"],
    },
    opacity=0.5,
)

fig.add_trace(px.scatter(
    df_user, x="Pendapatan/Panen (Rp)", y="Dana Darurat (Rp)",
    color="Profil", color_discrete_map={"⭐ Anda": "#1e40af"},
    symbol_sequence=["star"],
).data[0])

fig.update_layout(title="Peta Ketahanan Ekonomi Keluarga Petani", height=500)
fig.update_traces(marker=dict(size=12), selector=dict(name="⭐ Anda"))
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.subheader("Distribusi Profil")

counts = pd.Series(mapped).value_counts().sort_index()
df_dist = pd.DataFrame({
    "Profil": [PROFIL[i]["nama"] for i in counts.index],
    "Jumlah": counts.values,
})

fig2 = px.pie(df_dist, names="Profil", values="Jumlah",
              color="Profil",
              color_discrete_map={
                  PROFIL[0]["nama"]: PROFIL[0]["color"],
                  PROFIL[1]["nama"]: PROFIL[1]["color"],
                  PROFIL[2]["nama"]: PROFIL[2]["color"],
              })
fig2.update_layout(title="Proporsi Profil Ketahanan (Simulasi 200 Keluarga)", height=400)
st.plotly_chart(fig2, use_container_width=True)
