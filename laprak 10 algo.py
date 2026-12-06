#Keisha Maulia Attahyah
#065002600004
#Laporan praktikum alogaritma dan pemograman modul 10

'''latiha pertama'''
def bubble_sort(data):
    n = len(data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


def binary_search(data, target):
    low = 0
    high = len(data) - 1

    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


angka_acak = [45, 12, 89, 7, 34, 23, 56]
target_cari = 34

data_terurut = bubble_sort(angka_acak.copy())
hasil = binary_search(data_terurut, target_cari)

print("Data awal:", angka_acak)
print("Data setelah diurutkan:", data_terurut)

if hasil != -1:
    print(f"Elemen {target_cari} ditemukan pada indeks ke-{hasil} (setelah diurutkan).")
else:
    print(f"Elemen {target_cari} tidak ditemukan.")
    
'''Latihan kedua'''
def recursive_bubble_sort(arr, n=None):
    if n is None:
        n = len(arr)

    if n <= 1:
        return arr

    swapped = False
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
            swapped = True

    if not swapped:
        return arr

    return recursive_bubble_sort(arr, n - 1)


data = [64, 34, 25, 12, 22, 11, 90]
print("Data sebelum diurutkan :", data)

sorted_data = recursive_bubble_sort(data.copy())
print("Data setelah diurutkan :", sorted_data)
