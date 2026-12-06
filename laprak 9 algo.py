#Keisha Maulia Attahyah
#065002600004
#Laporan praktikum algoritma dan pemograman modul

'''latihan pertama'''
nama = input("Masukkan Nama mu: ")
umur = input("Masukkan Umur mu: ")
alamat = input("Masukkan Alamatmu: ")
email = input("Masukkan Emailmu: ")
dosen_wali = input("Masukkan Dosen Walimu: ")

print("\nBerikut Ini Data Kamu")
print(f"Nama: {nama}")
print(f"Umur: {umur}")
print(f"Alamat: {alamat}")
print(f"Email: {email}")
print(f"Dosen Wali: {dosen_wali}")

#Keisha Maulia Attahyah
#065002600004
#Laporan praktikum algoritma dan pemograman modul

'''latihan kedua'''
def buat_file():
    nama_file = input("Masukkan Nama File: ")
    nama = input("Masukkan Namamu: ")
    nim = input("Masukkan NIM kamu: ")
    angkatan = input("Masukkan tahun angkatanmu: ")
    with open(f"{nama_file}.txt", "w", encoding="utf-8") as file:
        file.write(f"Nama: {nama}\n")
        file.write(f"NIM: {nim}\n")
        file.write(f"Angkatan: {angkatan}\n")
    print("\nFile Berhasil Dibuat\n")
def baca_file():
    nama_file = input("Masukkan Nama File: ")
    try:
        with open(f"{nama_file}.txt", "r", encoding="utf-8") as file:
            print("\n" + file.read().strip())
    except FileNotFoundError:
        print("\nFile tidak ditemukan.\n")
def tambah_teks():
    nama_file = input("Masukkan Nama File: ")
    sahabat = input("Masukkan Nama Sahabatmu: ")
    catatan = input("Masukkan Catatan Tambahan kamu: ")
    with open(f"{nama_file}.txt", "a", encoding="utf-8") as file:
        file.write(f"Nama Sahabat: {sahabat}\n")
        file.write(f"Catatan: {catatan}\n")
    print("\nData Berhasil Ditambahkan\n")
def jalankan_program():
    while True:
        print("----- Program File Handling -----")
        print("1. Membuat dan Menulis File")
        print("2. Membaca File")
        print("3. Menambahkan Text Pada File")
        print("4. Keluar Dari Program\n")

        pilihan = input("Masukkan Pilihan Berupa Angka (1/2/3/4): ").strip()

        if pilihan == "1":
            buat_file()
        elif pilihan == "2":
            baca_file()
        elif pilihan == "3":
            tambah_teks()
        elif pilihan == "4":
            print("Terima Kasih Sudah Menggunakan Program Saya")
            break
        else:
            print("\nPilihan tidak valid, silakan masukkan 1, 2, 3, atau 4.\n")
jalankan_program()
