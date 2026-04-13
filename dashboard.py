import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Style seaborn (biar sama kayak Colab)
sns.set_style("whitegrid")

# ======================
# LOAD DATA
# ======================
df = pd.read_csv('main_data.csv')

# Mapping nama bulan
month_names = {
    1:'Januari',2:'Februari',3:'Maret',4:'April',5:'Mei',6:'Juni',
    7:'Juli',8:'Agustus',9:'September',10:'Oktober',11:'November',12:'Desember'
}
df['month_name'] = df['mnth'].map(month_names)

# ======================
# HEADER
# ======================
st.title('🚲 Dashboard Bike Sharing')
st.markdown("Analisis penyewaan sepeda berdasarkan hari dan bulan")

# ======================
# FILTER
# ======================
selected_month = st.selectbox(
    'Pilih Bulan',
    sorted(df['mnth'].unique())
)

df_filtered = df[df['mnth'] == selected_month]

# ======================
# KPI
# ======================
st.subheader('Ringkasan')

col1, col2 = st.columns(2)

col1.metric("Total Penyewaan", int(df_filtered['cnt'].sum()))
col2.metric("Rata-rata Penyewaan", int(df_filtered['cnt'].mean()))

# ======================
# INSIGHT HARI (FIX DI SINI)
# ======================
st.subheader('Insight Hari Kerja vs Libur')

avg_rentals = df_filtered.groupby('workingday')['cnt'].mean()

if 0 in avg_rentals and 1 in avg_rentals:
    difference = avg_rentals[1] - avg_rentals[0]
    percentage_diff = (difference / avg_rentals[0]) * 100

    st.write(f"Rata-rata Hari Kerja: {avg_rentals[1]:.2f}")
    st.write(f"Rata-rata Libur: {avg_rentals[0]:.2f}")
    st.write(f"Selisih: {difference:.2f}")

    # 🔥 LOGIKA DIPERBAIKI
    if percentage_diff > 0:
        st.success(f"Penyewaan pada hari kerja lebih tinggi sebesar {percentage_diff:.2f}% dibanding hari libur")
    elif percentage_diff < 0:
        st.error(f"Penyewaan pada hari kerja lebih rendah sebesar {abs(percentage_diff):.2f}% dibanding hari libur")
    else:
        st.info("Penyewaan pada hari kerja dan hari libur sama")
else:
    st.warning("Data tidak cukup untuk dibandingkan")

# ======================
# GRAFIK HARI (SEABORN)
# ======================
st.subheader('Grafik Hari Kerja vs Libur')

fig, ax = plt.subplots()

sns.barplot(data=df_filtered, x='workingday', y='cnt', ci=None, ax=ax)

ax.set_title(f'Perbandingan Penyewaan - {month_names[selected_month]}')
ax.set_xlabel('Kategori Hari')
ax.set_ylabel('Rata-rata Penyewaan')
ax.set_xticks([0,1])
ax.set_xticklabels(['Libur', 'Hari Kerja'])

st.pyplot(fig)

# ======================
# GRAFIK BULANAN (INTERAKTIF)
# ======================
st.subheader('Pola Penyewaan Sepeda Berdasarkan Bulan')

monthly_analysis = df[df['mnth'] <= selected_month] \
    .groupby('mnth')['cnt'].mean().sort_index()

monthly_analysis = monthly_analysis.reindex(range(1,13))

fig2, ax2 = plt.subplots()

sns.lineplot(
    x=monthly_analysis.index,
    y=monthly_analysis.values,
    marker='o',
    ax=ax2
)

ax2.set_title(f'Tren Penyewaan hingga {month_names[selected_month]}')
ax2.set_xlabel('Bulan')
ax2.set_ylabel('Rata-rata Penyewaan')
ax2.set_xticks(range(1,13))

st.pyplot(fig2)

# ======================
# INSIGHT BULANAN
# ======================
st.subheader('Insight Bulanan')

monthly_full = df.groupby('mnth')['cnt'].mean()

max_month = monthly_full.idxmax()
min_month = monthly_full.idxmin()

st.write(f"Bulan dengan penyewaan tertinggi: {month_names[max_month]}")
st.write(f"Bulan dengan penyewaan terendah: {month_names[min_month]}")