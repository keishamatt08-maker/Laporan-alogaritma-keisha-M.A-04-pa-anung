#Keisha Maulia Attahyah
#065002600004
#Laporan praktikum algoritma dam pemograman modul 7

'''latihan pertama'''
def cek_prima(angka):
    if angka <= 1:
        return False
    for i in range(2, int(angka ** 0.5) + 1):
        if angka % i == 0:
            return False
    return True

def tampilkan_hasil(angka):
    if cek_prima(angka):
        print(f"{angka} adalah bilangan Prima")
    else:
        print(f"{angka} bukanlah bilangan Prima")
bilangan = int(input("Masukkan angka: "))
tampilkan_hasil(bilangan)

'''latihan kedua'''
def tentukan_akhiran(angka):
    if angka % 10 == 1:
        akhiran = "st"
    elif angka % 10 == 2:
        akhiran = "nd"
    elif angka % 10 == 3:
        akhiran = "rd"
    else:
        akhiran = "th"
    return (angka, akhiran)


def jalankan_program():
    print("Ordinal Number")
    print("ketik 0 untuk menghentikan program")

    while True:
        angka = int(input("masukkan angka: "))
        hasil = tentukan_akhiran(angka)
        print(hasil)
        if angka == 0:
            print("terima kasih telah menggunakan program saya")
            break

jalankan_program()
