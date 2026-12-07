"""
Hari 1 — Kalkulator Sederhana
Belajar: input(), float, if/elif/else
Jalankan: python main.py
Tantangan: tambah operasi pangkat (**) dan sisa bagi (%).
"""

print("=== Kalkulator Sederhana ===")

angka1 = float(input("Masukkan angka pertama: "))
operasi = input("Operasi (+, -, *, /): ")
angka2 = float(input("Masukkan angka kedua: "))

if operasi == "+":
    hasil = angka1 + angka2
elif operasi == "-":
    hasil = angka1 - angka2
elif operasi == "*":
    hasil = angka1 * angka2
elif operasi == "/":
    if angka2 == 0:
        print("Tidak bisa dibagi 0!")
        raise SystemExit
    hasil = angka1 / angka2
else:
    print("Operasi tidak dikenal.")
    raise SystemExit

print(f"Hasil: {angka1} {operasi} {angka2} = {hasil}")
