# Sales Intelligence Dashboard

Dashboard analisis penjualan interaktif berbasis web yang dibangun menggunakan **Python**, **Pandas**, **Plotly**, dan **Streamlit**. Aplikasi ini dirancang untuk memudahkan pemantauan kinerja penjualan, eksplorasi pola bisnis, dan penelusuran detail transaksi secara dinamis.

---

## Fitur Utama

1. **Navigasi 3 Halaman Terstruktur:**
   * **Overview:** Ringkasan KPI utama dalam grid 3 kolom (*Total Revenue*, *Total Transactions*, *Unique Customers*, *Average Transaction*, *Units Sold*, dan *Highest Transaction*), grafik tren pendapatan bulanan, kontribusi kategori, wilayah, kanal penjualan, serta *business insights* otomatis.
   * **Analytics:** Perbandingan performa kategori, wilayah, dan kanal secara mendalam, dilengkapi *drill-down* produk per kategori dan tabel peringkat produk (*product ranking*).
   * **Transactions:** Fitur pencarian transaksi (*transaction ID*, pelanggan, produk, kategori, wilayah, kanal), ringkasan hasil pencarian, tabel detail transaksi, dan tombol unduh data hasil filter dalam format CSV.
2. **Filter Interaktif di Sidebar:** Menyaring data secara dinamis berdasarkan rentang tanggal, kategori produk, wilayah, dan kanal penjualan.
3. **Fleksibilitas Sumber Data:**
   * Menggunakan **dataset bawaan** yang tersimpan di `data/transaksi_penjualan.csv`.
   * Mendukung **unggah file CSV mandiri** (*file uploader*) langsung dari sidebar selama mengikuti struktur kolom yang dibutuhkan.
4. **Tema Hijau Sage & Light Mode Terintegrasi:** Menggunakan konfigurasi resmi `.streamlit/config.toml` dan custom CSS agar kontras teks, input, dan grafik tetap konsisten dan nyaman dibaca.

---

## Struktur Proyek

```text
bigdata_dashboard/
├── .streamlit/
│   └── config.toml                # Konfigurasi tema Light & palet Hijau Sage (#426B50)
├── data/
│   └── transaksi_penjualan.csv    # Dataset default (opsional / bisa diganti)
├── app.py                         # Kode utama dashboard Streamlit (Sales Intelligence)
├── generate_data.py               # Skrip pembangkit dataset sintetis CSV
├── requirements.txt               # Daftar pustaka Python yang dibutuhkan
└── README.md                      # Dokumentasi proyek
```

---

## Format Dataset (CSV)

Dashboard ini dapat membaca **dataset bawaan** maupun **dataset CSV unggahan sendiri**, selama memiliki kolom wajib berikut:

| Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `transaction_id` | `string` | ID unik transaksi |
| `tanggal` | `date / datetime` | Tanggal transaksi (disarankan format `YYYY-MM-DD`) |
| `customer_id` | `string` | ID pelanggan |
| `produk` | `string` | Nama produk yang dibeli |
| `kategori` | `string` | Kelompok atau kategori produk |
| `wilayah` | `string` | Kota atau wilayah transaksi |
| `kanal` | `string` | Saluran penjualan (misalnya *Website, Mobile App, Marketplace*) |
| `jumlah` | `integer` | Jumlah unit yang terjual |
| `harga_satuan` | `numeric` | Harga per unit dalam Rupiah |
| `diskon` | `float` | Persentase diskon dalam bentuk desimal (misalnya `0.10` untuk 10%) |
| `total_penjualan` | `numeric` | Nilai akhir transaksi setelah diskon dalam Rupiah |

---

## Cara Menjalankan Proyek

### 1. Persiapan Lingkungan

Pastikan Python 3.9 atau lebih baru sudah terinstal. Buka terminal di dalam folder proyek, lalu buat dan aktifkan *virtual environment*:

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

*(Jika terjadi kendala SSL/proxy pada jaringan tertentu, gunakan: `pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt`)*

### 3. Menyiapkan Dataset (Opsional)

Anda memiliki dua opsi sumber data:

* **Gunakan dataset bawaan:** Pastikan file `data/transaksi_penjualan.csv` sudah tersedia. Jika belum ada, buat dataset contoh dengan menjalankan:

  ```bash
  python generate_data.py
  ```
* **Gunakan dataset sendiri:** Anda dapat langsung menjalankan dashboard tanpa mengubah file lokal, lalu mengunggah file CSV melalui menu **Data source → Upload dataset CSV** di sidebar.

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

## Catatan Penggunaan

* Seluruh KPI, grafik, dan tabel akan otomatis mengikuti dataset aktif dan kombinasi filter yang dipilih.
* Jika dataset tidak memuat informasi biaya pokok penjualan (HPP), margin keuntungan, atau stok barang, analisis akan difokuskan pada indikator pendapatan kotor (*revenue*).
