# Sortir Data oleh NIM 7312511005 
# Program menghapus item <= 10 menggunakan pop()

def hapus_item_kecil(data):
    # Loop mundur agar pop() tidak mengacaukan index saat penghapusan
    for i in range(len(data) - 1, -1, -1):
        if data[i] <= 10:
            data.pop(i)   # Hapus item yang bernilai <= 10

    return data


# Contoh input
daftar_item = [12, 4, 67, 89, 3, 90, 44, 12, 1, 2, 100, 5, 78, 99]

print("Daftar awal :", daftar_item)

hasil = hapus_item_kecil(daftar_item)

print("Hasil akhir :", hasil)
