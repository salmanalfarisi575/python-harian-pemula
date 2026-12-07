"""
Hari 2 — Tebak Angka
Belajar: random, while, if/elif/else, percobaan (attempt)
Jalankan: python main.py
Tantangan: batasi jadi 5 kali tebakan, lalu beri tahu jawabannya kalau gagal.
"""
import random

angka_rahasia = random.randint(1, 100)
percobaan = 0

print("=== Tebak Angka 1-100 ===")
print("Aku sudah memilih angka. Coba tebak!")

while True:
    tebakan = int(input("Tebakanmu: "))
    percobaan += 1

    if tebakan < angka_rahasia:
        print("Terlalu kecil, coba lagi.")
    elif tebakan > angka_rahasia:
        print("Terlalu besar, coba lagi.")
    else:
        print(f"Benar! Angkanya {angka_rahasia}. Kamu menebak {percobaan} kali.")
        break
