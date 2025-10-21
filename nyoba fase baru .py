print("-------------------------")
print("  PROGRAM hitung gaji karyawan ")
print("-------------------------")

#input
nama_karyawan = input("masukan nama karyawan : ")
jabatan_karyawan = input("masukan jabatan karyawan [hrd/kyb]: ")
gaji_pokok = int(input("masukan gaji pokok : " ))
bonus = int(input("masukan bonus : "))
tunjangan = int(input("masukan tunjangan : "))
telat = int(input("masukan jumlah telat (dalam hari) : "))
potongan = telat * 10000
#total gaji bersih
gaji_bersih = gaji_pokok + bonus + tunjangan - potongan

#input
if jabatan_karyawan == "hrd":
    jabatan_karyawan = "direktur" 
    gaji_pokok = 200000
    tunjangan = 400000
    bonus = 500000
    potongan = telat - 250000
else:
    jabatan_karyawan = "karyawan biasa"
    gaji_pokok = 100000
    tunjangan = 100000
    bonus = 200000
    potongan = telat - 15000

gaji_bersih = gaji_pokok + bonus + tunjangan - potongan


#cetak hasil 
print("-------------------------")
print("  STRUK GAJI KARYAWAN ")
print("-------------------------")
print("nama karyawan :", nama_karyawan)
print("jabatan karyawan :", jabatan_karyawan)
print("gaji pokok :", gaji_pokok)
print("bonus :", bonus)
print("tunjangan :", tunjangan)
print("potongan karena telat :", potongan)
print("gaji bersih :", gaji_bersih)
print("total gaji yang di terima : Rp ", gaji_bersih)
