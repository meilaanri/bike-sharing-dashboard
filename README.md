# Bike Sharing Dashboard 🚲

## Deskripsi
Proyek ini bertujuan untuk menganalisis pola penyewaan sepeda menggunakan dataset Bike Sharing. Analisis dilakukan untuk mengetahui perbandingan jumlah penyewaan berdasarkan **bulan** serta **hari kerja dan hari libur**.

---

## Setup Environment

### 1. Install Python
Pastikan Python sudah terinstall di komputer Anda.

### 2. Install Library
Jalankan perintah berikut pada CMD / Terminal:

```bash
pip install -r requirements.txt
```

---

## Menjalankan Dashboard

Masuk ke folder project:

```bash
cd submission
```

Jalankan aplikasi Streamlit:

```bash
python -m streamlit run dashboard.py
```

---

## Struktur Direktori

```bash
submission/
├── dashboard.py
├── main_data.csv
├── notebook.ipynb
├── README.md
├── requirements.txt
└── url.txt
```

---

## Insight Analisis

### 1. Berdasarkan Bulan
- Dashboard menampilkan tren rata-rata jumlah penyewaan sepeda pada setiap bulan.
- Dapat diketahui bulan dengan jumlah penyewaan tertinggi dan terendah.

### 2. Berdasarkan Hari
- Hari kerja memiliki jumlah penyewaan yang berbeda dibandingkan hari libur.
- Perbandingan ini membantu memahami pola penggunaan sepeda untuk aktivitas rutin maupun non-rutin.

---

## Dashboard
Dashboard interaktif dibuat menggunakan Streamlit untuk memvisualisasikan:
- Tren penyewaan berdasarkan bulan
- Perbandingan hari kerja vs hari libur
- Ringkasan total dan rata-rata penyewaan
