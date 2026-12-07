#Keisha Maulia Attahyah
#065002600004
#Laporan Praktikum algoritma dan pemograman modul 11

'''Latihan Pertama'''
class mahasiswa:
    total_mahasiswa = 0

    def __init__(self, nama, nim, angkatan):
        self.nama = nama
        self.nim = nim
        self.angkatan = angkatan
        mahasiswa.total_mahasiswa += 1

    def tampilkan_biodata(self):
        print(f"Nama:  {self.nama}")
        print(f"Nim:  {self.nim}")
        print(f"Angkatan:  {self.angkatan}")
        print()
        print(f"Total Mahasiswa {mahasiswa.total_mahasiswa}")


nama_input = input("Masukkan Namamu: ")
nim_input = input("Masukkan NIM kamu: ")
angkatan_input = input("Masukkan Tahun Angkatanmu: ")

mhs1 = mahasiswa(nama_input, nim_input, angkatan_input)
mhs1.tampilkan_biodata()


'''latihan kedua'''
class DataObjek:
    def __init__(self, nama=None, nilai=None):
        self._nama = nama
        self._nilai = nilai

    # Getter
    def get_nama(self):
        return self._nama

    def get_nilai(self):
        return self._nilai

    # Setter
    def set_nama(self, nama):
        self._nama = nama

    def set_nilai(self, nilai):
        self._nilai = nilai

    def hapus_data(self):
        self._nama = None
        self._nilai = None


objek = None

while True:
    print("===== Program OOP =====")
    print("1. Mendeklarasikan Objek")
    print("2. Menampilkan Objek")
    print("3. Merubah Nilai Objek")
    print("4. Menghapus Objek")
    print("5. Keluar Dari Program")
    print()

    pilihan = input("Masukkan Pilihan Berupa Angka (1/2/3/4/5): ").strip()

    if pilihan == "1":
        nama = input("Masukkan Namamu: ")
        nilai = input("Masukkan Nilaimu: ")
        objek = DataObjek(nama, nilai)
        print("Data Berhasil Ditambahkan")
        print()

    elif pilihan == "2":
        if objek is None:
            print("Nama: None")
            print("Nilai: None")
        else:
            print(f"Nama: {objek.get_nama()}")
            print(f"Nilai: {objek.get_nilai()}")
        print()

    elif pilihan == "3":
        if objek is None:
            print("Objek belum dideklarasikan.")
        else:
            target = input("Apa yang ingin diubah (Nama/Nilai): ").strip().lower()
            if target == "nama":
                nama_baru = input("Masukkan Nama: ")
                objek.set_nama(nama_baru)
                print("Data Nama Berhasil Dirubah")
            elif target == "nilai":
                nilai_baru = input("Masukkan Nilai: ")
                objek.set_nilai(nilai_baru)
                print("Data Nilai Berhasil Dirubah")
            else:
                print("Pilihan tidak valid.")
        print()

    elif pilihan == "4":
        if objek is not None:
            objek.hapus_data()
        print("Data Berhasil Dihapus")
        print()

    elif pilihan == "5":
        print("Terima Kasih Sudah Menggunakan Program Saya")
        break

    else:
        print("Pilihan tidak valid, silakan masukkan angka 1-5.")
        print()
        
