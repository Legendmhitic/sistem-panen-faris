
def hitung_total(berat, harga):
    return berat * harga

komoditas = "Stroberi"
berat = 50
harga = 40000

total = hitung_total(berat, harga)

print("SISTEM PENCATATAN HASIL PANEN")
print("Komoditas:", komoditas)
print("Berat panen:", berat, "kg")
print("Harga per kg: Rp", harga)
print("Total pendapatan: Rp", total)
