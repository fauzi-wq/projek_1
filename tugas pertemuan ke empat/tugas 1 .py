#Input
pembeli = input("Input Nama Pembeli : ")
no_hp = input("Input No. Handphone : ")
jurusan = input("Input Jurusan [SBY/BL/LMP] : ").upper()

#Proses
if jurusan=="SBY":
    namajurusan="Surabaya"
    harga=300000
elif jurusan=="BL":
    namajurusan="Bali"
    harga=350000
else :
    namajurusan="Lampung"
    harga=500000


#Input Jumlah Beli
jumlah=int(input("Masukkan Jumlah Beli : "))
#proses potongan
if jumlah >= 3:
    potongan = (jumlah * harga) * 0.1
else:
    potongan = 0

# hitung total setelah menentukan potongan
total = (jumlah * harga) - potongan


#Cetak Hasil
print("------------------------------------")
print(" PENJUALAN TIKET BUS")
print(" XYZ")
print("------------------------------------")
print("Nama Pembeli :", pembeli)
print("No. Handphone :", no_hp)
print("Kode Jurusan yang dipilih :", jurusan)
print("Nama Kota Tujuan :", namajurusan)
print(f"Harga/pcs : Rp {harga:,}")
print("Jumlah Beli :", jumlah)
print("------------------------------------")
print(f"Potongan yang didapat : Rp {int(potongan):,}")
print(f"Total Bayar : Rp {int(total):,}")

while True:
    try:
        ubay = int(input("Masukkan Uang Bayar : "))
        break
    except ValueError:
        print("Masukkan angka untuk uang bayar.")

uangkembali = ubay - total
print(f"Uang Kembali : Rp {int(uangkembali):,}")
