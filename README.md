
# 📊 Sales Analytics Dashboard

Dashboard interaktif untuk menganalisis data penjualan menggunakan Python dan Streamlit. Project ini dikembangkan untuk memenuhi kegiatan Praktikum Big Data Pertemuan 14.

Dashboard menyajikan informasi performa penjualan melalui KPI, visualisasi tren, analisis kategori, wilayah, kanal penjualan, serta data transaksi.

---

## ✨ Fitur Utama

### 1. Ringkasan Performa
- Total penjualan.
- Jumlah transaksi.
- Jumlah pelanggan unik.
- Rata-rata nilai transaksi.
- Total unit terjual.
- Transaksi dengan nilai tertinggi.
- Grafik tren penjualan berdasarkan periode.

### 2. Analisis Penjualan
- Analisis penjualan berdasarkan kategori produk.
- Analisis penjualan berdasarkan wilayah.
- Analisis kontribusi kanal penjualan.
- Analisis 10 produk teratas.
- Tabel peringkat produk berdasarkan omzet.

### 3. Data Transaksi
- Menampilkan data transaksi secara interaktif.
- Pencarian berdasarkan ID transaksi, pelanggan, produk, kategori, wilayah, dan kanal.
- Filter berdasarkan periode, kategori, wilayah, dan kanal.
- Ekspor data hasil filter ke format CSV.

### 4. Pengelolaan Dataset
- Upload dataset dengan format CSV.
- Membaca dataset dari folder lokal.
- Validasi kolom dan tipe data.
- Menghapus data transaksi duplikat berdasarkan ID transaksi.

---

## 🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Framework dashboard interaktif |
| Pandas | Pengolahan dan analisis data |
| NumPy | Dukungan komputasi numerik |
| Plotly | Visualisasi data interaktif |
| CSS | Kustomisasi tampilan dashboard |

---

## 📁 Struktur Project

```text
sales-analytics/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
└── data/
    └── transaksi_penjualan.csv
```

Keterangan:

- `app.py` : Program utama dashboard.
- `requirements.txt` : Daftar library yang dibutuhkan.
- `README.md` : Dokumentasi project.
- `data/` : Folder penyimpanan dataset transaksi.

---

## ⚙️ Instalasi dan Persiapan

### 1. Clone Repository

```bash
git clone https://github.com/USERNAME/REPOSITORY.git
```

Masuk ke folder project:

```bash
cd sales-analytics
```

### 2. Buat Virtual Environment (Opsional)

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalasi Dependencies

```bash
pip install -r requirements.txt
```

### 4. Persiapkan Dataset

Letakkan dataset CSV pada direktori:

```text
data/transaksi_penjualan.csv
```

Dashboard juga menyediakan fitur upload CSV secara langsung melalui sidebar.

### 5. Jalankan Dashboard

```bash
streamlit run app.py
```

Setelah dijalankan, aplikasi dapat diakses melalui browser pada alamat:

```text
http://localhost:8501
```

---

## 📋 Format Dataset

Dataset harus memiliki kolom berikut:

| Nama Kolom | Keterangan |
|---|---|
| transaction_id | ID transaksi |
| tanggal | Tanggal transaksi |
| customer_id | ID pelanggan |
| produk | Nama produk |
| kategori | Kategori produk |
| wilayah | Wilayah penjualan |
| kanal | Kanal penjualan |
| jumlah | Jumlah produk terjual |
| harga_satuan | Harga satuan produk |
| diskon | Nilai diskon |
| total_penjualan | Total nilai penjualan |

**Catatan:** Nama kolom harus sesuai dengan format yang digunakan pada program.

---

## 📈 Metode Analisis

Dashboard menggunakan pendekatan analisis deskriptif untuk mengolah dan menyajikan informasi dari data transaksi penjualan.

Beberapa indikator yang dihitung:

**Total Penjualan**

```text
Total Penjualan = Σ Total Penjualan setiap transaksi
```

**Jumlah Transaksi**

```text
Jumlah Transaksi = COUNT(DISTINCT transaction_id)
```

**Pelanggan Unik**

```text
Pelanggan Unik = COUNT(DISTINCT customer_id)
```

**Rata-rata Transaksi**

```text
Rata-rata = Total Penjualan / Jumlah Transaksi
```

**Unit Terjual**

```text
Unit Terjual = Σ jumlah produk
```

---

## 🎨 Tampilan Dashboard

Dashboard menggunakan konsep desain Professional Blue & White dengan karakteristik:

- Dominasi warna navy dan biru.
- Background terang dan bersih.
- Tipografi dengan kontras tinggi.
- Kartu KPI yang informatif.
- Grafik interaktif.
- Layout responsif dan terstruktur.

---

## 🎓 Informasi Project

**Nama Project:** Sales Analytics Dashboard  
**Mata Kuliah:** Big Data  
**Kegiatan:** Praktikum Big Data Pertemuan 14  
**Framework:** Streamlit  
**Bahasa Pemrograman:** Python  

---

## 📌 Catatan

Project ini dikembangkan sebagai media pembelajaran pengolahan, analisis, dan visualisasi data penjualan menggunakan Python.

Hasil analisis bergantung pada kualitas, kelengkapan, dan konsistensi dataset yang digunakan.

---

**Sales Analytics Dashboard**  
*Turning Sales Data into Meaningful Insights.*
