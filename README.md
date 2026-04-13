# bike-sharing-dashboard
Dashboard interaktif berbasis **Streamlit** untuk menganalisis pola penyewaan sepeda berdasarkan **bulan**, **hari kerja**, dan **hari libur**.

Proyek ini menggunakan dataset bike sharing yang divisualisasikan melalui grafik dan insight sederhana untuk membantu memahami tren penyewaan sepeda.

## 📌 Deskripsi Dashboard
Dashboard ini dibuat menggunakan **Python** dan **Streamlit** dengan beberapa fitur utama, yaitu:
### 🔹 Filter Bulan
Pengguna dapat memilih bulan tertentu untuk melihat data penyewaan sepeda sesuai bulan yang dipilih.
### 🔹 Ringkasan Data
Menampilkan informasi:
- **Total Penyewaan**
- **Rata-rata Penyewaan**
### 🔹 Insight Hari Kerja vs Libur
Dashboard membandingkan rata-rata jumlah penyewaan pada:
- **Hari kerja**
- **Hari libur**

Serta menampilkan:
- selisih jumlah penyewaan
- persentase perbedaan

### 🔹 Visualisasi Grafik
Terdapat 2 visualisasi utama:
- **Bar chart** perbandingan hari kerja vs libur
- **Line chart** tren penyewaan per bulan
### 🔹 Insight Bulanan
Menampilkan:
- bulan dengan penyewaan tertinggi
- bulan dengan penyewaan terendah

## 🛠️ Tools & Library
Library yang digunakan sesuai file `requirements.txt`:
- `streamlit`
- `pandas`
- `matplotlib`
- `seaborn`

## 📂 Struktur File
```bash
├── dashboard.py
├── main_data.csv
├── requirements.txt
└── README.md
```

## ▶️ Cara Menjalankan Dashboard
### 1. Install dependencies

```bash
pip install -r requirements.txt
```
### 2. Jalankan Streamlit
```bash
streamlit run dashboard.py
```

---

## 📊 Dataset
Dataset utama yang digunakan adalah:

- `main_data.csv`

Kolom penting yang digunakan dalam dashboard:

- `mnth` → bulan
- `cnt` → jumlah penyewaan
- `workingday` → kategori hari
  - `0` = libur
  - `1` = hari kerja

---

## 📈 Hasil Analisis
Dashboard membantu menganalisis beberapa insight, seperti:

- perbandingan penyewaan antara hari kerja dan hari libur
- tren rata-rata penyewaan per bulan
- identifikasi bulan dengan penyewaan tertinggi dan terendah

---
## 👨‍💻 Author
Dibuat sebagai proyek analisis data dan dashboard visualisasi menggunakan Streamlit.
