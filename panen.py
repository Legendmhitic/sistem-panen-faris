
from input_panen import input_data
from laporan import tampilkan_laporan

def hitung_total(berat, harga):
    return berat * harga

def hitung_diskon(total, persen):
    return total * persen / 100

komoditas, berat, harga = input_data()

total = hitung_total(berat, harga)
diskon = hitung_diskon(total, 10)

tampilkan_laporan(komoditas, berat, harga, total, diskon)
