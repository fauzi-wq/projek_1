print("toko mainan anak :")
print(''' *************************** ''')

#input
masukan_nama_pembeli = input("masukan nama pembeli : ")
masukan_kode_mainan = input("masukan kode mainan : ")
masukan_harga = int(input("masukan harga mainan : "))
masukan_jumlah_beli = int(input("masukan jumlah beli : "))

#proses
total_bayar = masukan_harga * masukan_jumlah_beli

#output
print("nama pembeli :", masukan_nama_pembeli)
print("kode mainan :", masukan_kode_mainan)
print("harga :", masukan_harga)
print("jumlah beli :", masukan_jumlah_beli)
print("total bayar :", total_bayar)