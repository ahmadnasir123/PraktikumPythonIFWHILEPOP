# List Mahasiswa oleh NIM 7312511005 

mahasiswa = [
    {"nim": "7312511001", "nama": "Al Uns Osamiah Binti Anas"},
    {"nim": "7312511002", "nama": "Lettisia Nurdayenti"},
    {"nim": "7312511003", "nama": "Juhrial Amri"},
    {"nim": "7312511004", "nama": "Puad Hasanudin"},
    {"nim": "7312511005", "nama": "Ahmad Nasir"},
    {"nim": "7312511006", "nama": "Suryadi"},
    {"nim": "7312511007", "nama": "Badri Rohman"},
    {"nim": "7312511008", "nama": "Ikhsan Kurniawan"},
    {"nim": "7312511009", "nama": "Hajrul Khaira"},
    {"nim": "7312511010", "nama": "Aisyah Beningsari Mahadi"},
    {"nim": "7312511011", "nama": "Nashrullah Abdurrahman Hanif"},
    {"nim": "7312511012", "nama": "Juliansyah Yangu"},
    {"nim": "7312511013", "nama": "Muhammad Hikmah Husnuzon"},
    {"nim": "7312511014", "nama": "Yang Delila Salsabila"},
    {"nim": "7312511015", "nama": "Sentia Rahmadani"},
    {"nim": "7312511016", "nama": "Nanda Putra Perkasa"}
]


while True:
    print("\n=== MENU MAHASISWA ===")
    print("1. Tambah mahasiswa")
    print("2. Lihat daftar mahasiswa")
    print("3. Keluar")

    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        nim_baru = input("Masukkan NIM   : ")
        nama_baru = input("Masukkan Nama  : ")

        mahasiswa.append({"nim": nim_baru, "nama": nama_baru})
        print(">>> Data berhasil ditambahkan!")

    elif pilihan == "2":
        print("\n=== DAFTAR MAHASISWA ===")
        for idx, mhs in enumerate(mahasiswa, start=1):
            print(f"{idx}. NIM: {mhs['nim']} | Nama: {mhs['nama']}")

    elif pilihan == "3":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")
