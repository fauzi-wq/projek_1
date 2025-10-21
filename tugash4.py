# tugas mandiri pertemuan ke-4
print("-"*40)
print(" PROGRAM HITUNG GAJI KARYAWAN ")
print("-"*40)

# input
nama_karyawan = input("Masukan nama karyawan: ")
jabatan = input("Masukan golongan jabatan [1/2/3]: ").strip()
pendidikan = input("Masukan pendidikan [SMA/D1/D3/S1]: ").strip().upper()
jam_kerja = int(input("Masukan jam kerja: ").strip())
gaji_pokok = 300000

# menghitung tunjangan jabatan
if jabatan == "1":
    golonganjabatan = "Staff"
    tunjanganjabatan = 0.05 * gaji_pokok
elif jabatan == "2":
    golonganjabatan = "Supervisor"
    tunjanganjabatan = 0.10 * gaji_pokok
else:
    golonganjabatan = "Manajer"
    tunjanganjabatan = 0.15 * gaji_pokok

# menghitung tunjangan pendidikan
if pendidikan == "SMA":
    tunjanganpendidikan = 0.025
elif pendidikan == "D1":
    tunjanganpendidikan = 0.05
elif pendidikan == "D3":
    tunjanganpendidikan = 0.20
else:
    tunjanganpendidikan = 0.30

tunjanganpendidikan = tunjanganpendidikan * gaji_pokok

# menghitung honor lembur
jam_normal = 8
if jam_kerja > jam_normal:
    jam_lembur = jam_kerja - jam_normal
    honor_lembur = jam_lembur * 3500
else:
    jam_lembur = 0
    honor_lembur = 0

# menghitung gaji total
gaji_total = gaji_pokok + tunjanganjabatan + tunjanganpendidikan + honor_lembur

# output
print("-"*40)
print("   RINCIAN GAJI KARYAWAN   ")
print("-"*40)
print("Nama Karyawan       :", nama_karyawan)
print("Golongan Jabatan    :", golonganjabatan)
print("Pendidikan          :", pendidikan)
print("Jam Kerja           :", jam_kerja, "jam")
print("Jam Lembur          :", jam_lembur, "jam")
print("Gaji Pokok          : Rp", gaji_pokok)
print("Tunjangan Jabatan   : Rp", int(tunjanganjabatan))
print("Tunjangan Pendidikan: Rp", int(tunjanganpendidikan))
print("Honor Lembur        : Rp", honor_lembur)
print("Gaji Total          : Rp", int(gaji_total))
print("-"*40)



