
def hitung_total(berat, harga):
    return berat * harga

def hitung_diskon(total, persen):
    return total * persen / 100

komoditas = "Stroberi"
berat = 50
harga = 40000

total = hitung_total(berat, harga)
diskon = hitung_diskon(total, 10)
total_akhir = total - diskon

print("SISTEM PENCATATAN HASIL PANEN")
print("Komoditas:", komoditas)
print("Berat panen:", berat, "kg")
print("Harga per kg: Rp", harga)
print("Total pendapatan: Rp", total)
print("Diskon: Rp", diskon)
print("Total akhir: Rp", total_akhir)
