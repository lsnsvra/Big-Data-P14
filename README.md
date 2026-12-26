# Sales Intelligence Dashboard

Dashboard analisis penjualan interaktif berbasis web yang dibangun menggunakan **Python**, **Pandas**, **Plotly**, dan **Streamlit** untuk memenuhi tugas **Praktikum Big Data – Pertemuan 14 (Visualisasi Informasi Data Raya Interaktif)**.

**Disusun oleh:** Lusiana Savara (`312410480`)\
**Program Studi:** Teknik Informatika – Mata Kuliah Big Data

---

## Fitur Utama

1. **Top Navigation & 3 Halaman Terstruktur:**
   * **Overview:** Ringkasan KPI dalam grid 3 kolom, grafik tren pendapatan bulanan, kontribusi kategori, wilayah, kanal penjualan, serta *business insights* otomatis.
   * **Analytics:** Perbandingan performa kategori, wilayah, dan kanal secara mendalam, dilengkapi *drill-down* produk per kategori dan tabel peringkat (*product ranking*).
   * **Transactions:** Fitur pencarian transaksi (*transaction ID*, pelanggan, produk, kategori, wilayah), ringkasan hasil pencarian, tabel detail transaksi, dan tombol unduh CSV.
2. **Filter Interaktif di Sidebar:** Menyaring data secara dinamis berdasarkan rentang tanggal, kategori produk, wilayah, dan kanal penjualan.
3. **Unggah Dataset Mandiri:** Mendukung unggahan file CSV kustom langsung dari sidebar selama memiliki struktur kolom yang sesuai.
4. **Tema Hijau Sage & Light Mode Terintegrasi:** Menggunakan konfigurasi resmi `.streamlit/config.toml` dan custom CSS agar kontras teks, input, dan grafik tetap konsisten dan nyaman dibaca.

---

## Struktur Proyek

```text
bigdata_dashboard/
├── .streamlit/
│   └── config.toml                # Konfigurasi tema Light & palet Hijau Sage (#426B50)
├── data/
│   └── transaksi_penjualan.csv    # Dataset sintetis (500 transaksi tahun 2025)
├── app.py                         # Kode utama dashboard Streamlit (Sales Intelligence)
├── generate_data.py               # Skrip pembangkit dataset sintetis CSV
├── requirements.txt               # Daftar pustaka Python yang dibutuhkan
└── README.md                      # Dokumentasi proyek
```

---

## Ringkasan Dataset (`transaksi_penjualan_500.csv`)

Dataset bersifat sintetis untuk keperluan pembelajaran dengan periode **1 Januari 2025 – 31 Desember 2025** (`500` baris transaksi).

| Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `transaction_id` | `string` | ID unik transaksi (`TRX00001` – `TRX00500`) |
| `tanggal` | `datetime` | Tanggal transaksi (`YYYY-MM-DD`) |
| `customer_id` | `string` | ID pelanggan (`C0001` – `C0200`) |
| `produk` | `string` | Nama produk yang dibeli |
| `kategori` | `string` | Kelompok produk (*Elektronik, Fashion, Rumah Tangga, Olahraga*) |
| `wilayah` | `string` | Kota transaksi (*Jakarta, Bandung, Surabaya, Semarang, Yogyakarta*) |
| `kanal` | `string` | Saluran penjualan (*Website, Mobile App, Marketplace*) |
| `jumlah` | `integer` | Jumlah unit terjual (1–4 unit) |
| `harga_satuan` | `integer` | Harga per unit dalam Rupiah (Rp50.000 – Rp2.500.000) |
| `diskon` | `float` | Persentase diskon (`0.0`, `0.05`, `0.10`, `0.15`) |
| `total_penjualan` | `float` | Nilai akhir transaksi setelah diskon dalam Rupiah |

---

## Cara Menjalankan Proyek

### 1. Persiapan Lingkungan

Pastikan Python 3.9 atau lebih baru sudah terinstal. Buka terminal di dalam folder `bigdata_dashboard/`, lalu buat dan aktifkan *virtual environment*:

```bash
# Membuat virtual environment
python -m venv .venv

# Aktivasi (Windows)
.venv\Scripts\activate

# Aktivasi (macOS / Linux)
source .venv/bin/activate
```

### 2. Instalasi Dependensi

```bash
pip install -r requirements.txt
```

*(Jika terjadi error SSL/proxy pada jaringan tertentu, gunakan: `pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt`)*

### 3. Menyiapkan Dataset (Opsional)

Jika file `data/transaksi_penjualan.csv` belum tersedia atau ingin dibuat ulang:

```bash
python generate_data.py
```

### 4. Menjalankan Dashboard

```bash
streamlit run app.py
```

Browser akan terbuka otomatis di alamat `http://localhost:8501`. Untuk menghentikan aplikasi, tekan `Ctrl + C` di terminal.

---

## Konfigurasi Tema (`.streamlit/config.toml`)

```toml
[theme]
base = "light"
primaryColor = "#426B50"
backgroundColor = "#F5F7F2"
secondaryBackgroundColor = "#FFFFFF"
textColor = "#203B30"
font = "sans serif"
```

---

## Ringkasan Pengujian & KPI Utama (Dataset 500 Transaksi)

* **Total Revenue:** Rp 1.508.201.880
* **Total Transactions:** 500
* **Unique Customers:** 187
* **Average Transaction:** Rp 3.016.404
* **Units Sold:** 1.267 unit
* **Highest Transaction:** Rp 9.950.744 (`TRX00206` – 25 Februari 2025)
* **Top Performers:** Kategori **Olahraga**, Wilayah **Yogyakarta**, Kanal **Mobile App**, Produk **Raket**.

---

## Catatan Keterbatasan

Dataset yang digunakan bersifat sintetis dan tidak memuat data biaya pokok penjualan (HPP), margin keuntungan, stok barang, maupun biaya kampanye promosi, sehingga analisis hanya difokuskan pada indikator pendapatan kotor (*revenue*).
