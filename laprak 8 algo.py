#Keisha Maulia Attahyah
#065002600004
#Laporan praktikum alagoritma dan pemograman modul 8

'''latihan pertama'''
def jumlahkan_berurutan(sisa, ke=1):
    if sisa == 0:
        return 0

    bilangan = int(input(f"Masukkan bilangan ke-{ke}: "))
    return bilangan + jumlahkan_berurutan(sisa - 1, ke + 1)

jumlah = int(input("Masukkan Jumlah: "))
total = jumlahkan_berurutan(jumlah)
print(f"Hasil dari penjumlahan adalah: {total}")

'''latihan kedua'''
def pangkat_rekursif(base, power):
    if power == 0:
        return 1
    if power < 0:
        return 1 / pangkat_rekursif(base, -power)
    return base * pangkat_rekursif(base, power - 1)


def jalankan_program():
    print("Ini merupakan program pemangkatan negatif dan positif, tekan enter untuk berhenti")
    input_angka = input("Masukkan Angka: ")

    if input_angka == "":
        print("Program Selesai")
        return

    base = float(input_angka)
    if base.is_integer():
        base = int(base)

    power = int(input("Masukkan Pangkatnya: "))
    hasil = pangkat_rekursif(base, power)

    if isinstance(hasil, float) and hasil.is_integer():
        hasil = int(hasil)

    print(f"Hasilnya adalah: {hasil}\n")
    jalankan_program()

jalankan_program()
