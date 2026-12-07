"""
Hari 6 — Kasir & Pengeluaran
Belajar: dict, sum, format angka, loop input sampai selesai
Jalankan: python main.py
Tantangan: hitung juga rata-rata pengeluaran per item.
"""
belanja = {}

print("=== Kasir Sederhana ===")
print("Ketik 'selesai' kalau sudah selesai.")

while True:
    nama = input("Nama barang: ")
    if nama.lower() == "selesai":
        break
    harga = int(input(f"Harga {nama}: Rp "))
    belanja[nama] = belanja.get(nama, 0) + harga

print("\n--- Struk ---")
for nama, harga in belanja.items():
    print(f"{nama}: Rp{harga:,}")

total = sum(belanja.values())
print(f"Total: Rp{total:,}")
print(f"Jumlah item: {len(belanja)}")
