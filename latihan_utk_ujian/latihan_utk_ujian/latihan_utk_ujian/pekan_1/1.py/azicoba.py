print("===Toko Serbaguna===")

nama=input("masukkan nama:")
harga=int(input("Masukkan harga:"))
jumlah=int(input("masukkan jumlah:"))

total = harga*jumlah

#diskon
if total>= 100000:
   diskon = total * 0.10
else:
   diskon = 0

total_bayar = total - diskon

#struk
print("Nama barang:", nama)
print("harga barang:", harga)
print("total barang:", total)
print("total diskon:", diskon)
print("total bayar:", total_bayar)

print("===========================")
print("TERIMAKASI SUDAH BERBELANJA")