"""
Hari 3 — To-Do List
Belajar: list, while True, menu, append/remove, enumerate
Jalankan: python main.py
Tantangan: tambah fitur tandai selesai, dan simpan ke file todo.txt.
"""
tugas = []

while True:
    print("\n=== To-Do List ===")
    print("1. Lihat tugas")
    print("2. Tambah tugas")
    print("3. Hapus tugas")
    print("4. Keluar")

    pilihan = input("Pilih (1-4): ")

    if pilihan == "1":
        if not tugas:
            print("Belum ada tugas.")
        else:
            for i, t in enumerate(tugas, start=1):
                print(f"{i}. {t}")
    elif pilihan == "2":
        tugas.append(input("Tugas baru: "))
        print("Tugas ditambahkan.")
    elif pilihan == "3":
        nomor = int(input("Nomor tugas yang dihapus: "))
        if 1 <= nomor <= len(tugas):
            print(f"Dihapus: {tugas.pop(nomor - 1)}")
        else:
            print("Nomor tidak ada.")
    elif pilihan == "4":
        print("Sampai jumpa!")
        break
    else:
        print("Pilihan tidak valid.")
