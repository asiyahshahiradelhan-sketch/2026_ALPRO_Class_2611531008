print("==== TOKO MAJU JAYA ====")

nama = input("Nama barang: ")
harga = int(input("Harga barang: "))
jumlah = int(input("Jumlah barang: "))

total = jumlah * harga

#menentukan diskon
if harga >= 1000000:
    diskon = total * 0.10
else:
    diskon = 0

total_bayar = total - diskon

#menampilkan struk
print("===== STRUK PEMBELIAN =====")
print("Nama barang: ", nama)
print("Harga barang: ", harga)
print("Jumlah barang: ", jumlah)
print("Total harga: ", total)
print("Diskon: ", diskon)
print("Total pembayaran: ", total_bayar)

print("===========================")
print("Terimakasih Sudah Berbelanja")