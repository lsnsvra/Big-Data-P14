import os
import numpy as np
import pandas as pd

np.random.seed(42)
jumlah_data = 1000
tanggal = pd.date_range("2025-01-01", "2025-12-31", freq="D")

produk_kategori = {
    "Elektronik": ["Headphone", "Keyboard", "Mouse", "Monitor"],
    "Fashion": ["Kaos", "Jaket", "Sepatu", "Tas"],
    "Rumah Tangga": ["Lampu", "Blender", "Kipas", "Rak"],
    "Olahraga": ["Bola", "Matras", "Raket", "Botol Minum"],
}

wilayah = ["Jakarta", "Bandung", "Surabaya", "Semarang", "Yogyakarta"]
kanal = ["Website", "Mobile App", "Marketplace"]

rows = []
for i in range(1, jumlah_data + 1):
    kategori = np.random.choice(list(produk_kategori.keys()))
    produk = np.random.choice(produk_kategori[kategori])
    harga = int(np.random.randint(50000, 2500000))
    qty = int(np.random.randint(1, 5))
    diskon = float(np.random.choice([0, 0.05, 0.10, 0.15]))
    total = round(harga * qty * (1 - diskon), 2)

    rows.append({
        "transaction_id": f"TRX{i:05d}",
        "tanggal": np.random.choice(tanggal),
        "customer_id": f"C{np.random.randint(1, 301):04d}",
        "produk": produk,
        "kategori": kategori,
        "wilayah": np.random.choice(wilayah),
        "kanal": np.random.choice(kanal),
        "jumlah": qty,
        "harga_satuan": harga,
        "diskon": diskon,
        "total_penjualan": total,
    })

df = pd.DataFrame(rows)
df["tanggal"] = pd.to_datetime(df["tanggal"])
df = df.sort_values("tanggal")

os.makedirs("data", exist_ok=True)
df.to_csv("data/transaksi_penjualan.csv", index=False)

print("Dataset berhasil dibuat:", len(df), "baris")
print(df.head())
