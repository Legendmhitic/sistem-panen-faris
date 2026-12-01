
def tampilkan_laporan(komoditas, berat, harga, total, diskon):
    print("===== LAPORAN HASIL PANEN =====")
    print("Komoditas:", komoditas)
    print("Berat panen:", berat, "kg")
    print("Harga per kg: Rp", harga)
    print("Total pendapatan: Rp", total)
    print("Diskon: Rp", diskon)
    print("Pendapatan akhir: Rp", total - diskon)
