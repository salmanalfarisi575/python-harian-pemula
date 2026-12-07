"""
Hari 4 — Konversi Suhu
Belajar: def, return, dict sebagai peta pilihan
Jalankan: python main.py
Tantangan: tambah konversi ke Kelvin dan dari Fahrenheit ke Celsius.
"""

def celsius_ke_fahrenheit(c):
    return c * 9 / 5 + 32

def fahrenheit_ke_celsius(f):
    return (f - 32) * 5 / 9

def celsius_ke_kelvin(c):
    return c + 273.15

PILIHAN = {
    "1": ("Celsius ke Fahrenheit", celsius_ke_fahrenheit, "°F"),
    "2": ("Fahrenheit ke Celsius", fahrenheit_ke_celsius, "°C"),
    "3": ("Celsius ke Kelvin", celsius_ke_kelvin, "K"),
}

print("=== Konversi Suhu ===")
for kode, (nama, _, _) in PILIHAN.items():
    print(f"{kode}. {nama}")

kode = input("Pilih (1-3): ")
if kode not in PILIHAN:
    print("Pilihan tidak valid.")
    raise SystemExit

nama, fungsi, satuan = PILIHAN[kode]
nilai = float(input("Masukkan suhu: "))
print(f"Hasil: {fungsi(nilai):.2f} {satuan}")
