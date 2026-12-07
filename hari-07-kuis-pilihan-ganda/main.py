"""
Hari 7 — Kuis Pilihan Ganda
Belajar: list of dict, fungsi, skor, perulangan
Jalankan: python main.py
Tantangan: tambah 3 soalmu sendiri ke daftar SOAL.
"""
SOAL = [
    {"soal": "Ibukota Indonesia?", "pilihan": ["a. Jakarta", "b. Bandung", "c. Surabaya"], "jawaban": "a"},
    {"soal": "Hasil 7 x 8?", "pilihan": ["a. 54", "b. 56", "c. 48"], "jawaban": "b"},
    {"soal": "Python adalah bahasa?", "pilihan": ["a. Pemrograman", "b. Inggris", "c. Mesin"], "jawaban": "a"},
]

def jalankan_kuis():
    skor = 0
    print("=== Kuis Pilihan Ganda ===")
    for i, s in enumerate(SOAL, start=1):
        print(f"\n{i}. {s['soal']}")
        for p in s["pilihan"]:
            print("   " + p)
        jawab = input("Jawabanmu (a/b/c): ").lower().strip()
        if jawab == s["jawaban"]:
            print("Benar!")
            skor += 1
        else:
            print(f"Salah. Jawaban benar: {s['jawaban']}")
    print(f"\nSkor akhir: {skor}/{len(SOAL)}")

jalankan_kuis()
