# bike-sharing-dashboard
## Deskripsi
Dashboard ini dibuat menggunakan **Streamlit** sebagai media interaktif untuk menyampaikan hasil analisis data penyewaan sepeda.

Dashboard menampilkan visualisasi dan insight berdasarkan:
- bulan
- hari kerja
- hari libur

Sehingga pengguna dapat memahami pola tren penyewaan sepeda secara lebih mudah.

---

## Fitur Dashboard
Dashboard memiliki beberapa fitur utama, yaitu:

- **Filter bulan** untuk melihat data berdasarkan bulan tertentu
- **Ringkasan data** berupa total dan rata-rata penyewaan
- **Perbandingan hari kerja dan hari libur**
- **Bar chart** perbandingan rata-rata penyewaan
- **Line chart** tren penyewaan per bulan
- **Insight bulan tertinggi dan terendah**

---

## Setup Environment
Sebelum menjalankan dashboard, pastikan membuat **virtual environment terlebih dahulu** untuk menghindari konflik versi library.

### 1. Membuat Virtual Environment
```bash
python -m venv venv
```

### 2. Mengaktifkan Virtual Environment
#### Windows
```bash
venv\Scripts\activate
```

#### Mac/Linux
```bash
source venv/bin/activate
```

### 3. Masuk ke Folder Project
```bash
cd Downloads\Submission
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Menjalankan Dashboard
Jalankan perintah berikut untuk membuka dashboard Streamlit secara local:

```bash
streamlit run dashboard.py
```

---

## Struktur File
```bash
Submission/
├── dashboard.py
├── main_data.csv
├── requirements.txt
└── README.md
```

---

## Insight Hasil Analisis
Beberapa insight yang dapat diperoleh dari dashboard:

- perbandingan jumlah penyewaan pada hari kerja dan hari libur
- tren rata-rata penyewaan berdasarkan bulan
- identifikasi bulan dengan penyewaan tertinggi
- identifikasi bulan dengan penyewaan terendah
