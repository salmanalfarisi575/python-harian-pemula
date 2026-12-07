"""
Hari 5 — Generator Password
Belajar: random.choice, string, list, join
Jalankan: python main.py
Tantangan: pastikan password selalu berisi minimal 1 huruf besar, 1 angka, dan 1 simbol.
"""
import random
import string

print("=== Generator Password ===")
panjang = int(input("Panjang password (mis. 12): "))

karakter = string.ascii_letters + string.digits + "!@#$%^&*"
password = "".join(random.choice(karakter) for _ in range(panjang))

print(f"Password kamu: {password}")
print("Simpan di tempat aman, jangan dibagikan.")
