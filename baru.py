# Program Perhitungan Gaji Salesman
print("PROGRAM PERHITUNGAN GAJI SALESMAN")

# Input
jumlah_produk = int(input("Masukan jumlah produk yang terjual : "))
harga_satuan = int(input("Masukan harga satuan per produk : "))

# Proses menghitung total penjualan
total_penjualan = jumlah_produk * harga_satuan

# Gaji pokok
gaji_pokok = 5000000

# Menghitung bonus
if jumlah_produk > 100:
    bonus = 0.2 * total_penjualan  # bonus 20% dari total penjualan
    total_gaji = gaji_pokok + bonus
    print(f"Total gaji yang diterima : + {total_gaji}")
else:
    bonus = 0.1 * total_penjualan  # bonus 10% dari total penjualan
    total_gaji = gaji_pokok + bonus
    print(f"Total gaji yang diterima : + {total_gaji}")

# Output detail
print(f"Jumlah produk yang terjual : {jumlah_produk}")
print(f"Total penjualan : {total_penjualan}")
print(f"Gaji pokok : {gaji_pokok}")
print(f"Bonus : {bonus}")
print(f"Total gaji : {total_gaji}")
