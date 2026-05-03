# ======================================
#        PROGRAM KASIR PROFESIONAL
# ======================================

print("=" * 45)
print("         PROGRAM KASIR TOKO")
print("=" * 45)

# Input Data
nama_barang = input("Nama Barang        : ")
jumlah_barang = int(input("Jumlah Barang      : "))
harga_barang = int(input("Harga Satuan       : Rp "))

# Perhitungan Total
total_harga = jumlah_barang * harga_barang

# Menentukan Diskon
if total_harga >= 500000:
    persen_diskon = 25
elif total_harga >= 250000:
    persen_diskon = 15
elif total_harga >= 100000:
    persen_diskon = 10
else:
    persen_diskon = 0

# Hitung Diskon
diskon = total_harga * persen_diskon / 100

# Harga Setelah Diskon
subtotal = total_harga - diskon

# Pajak 11%
pajak = subtotal * 11 / 100

# Total Bayar
total_bayar = subtotal + pajak

# ======================================
#              OUTPUT
# ======================================

print("\n")
print("=" * 45)
print("              STRUK BELANJA")
print("=" * 45)

print(f"Nama Barang         : {nama_barang}")
print(f"Jumlah Barang       : {jumlah_barang}")
print(f"Harga Satuan        : Rp {harga_barang:,}")
print("-" * 45)

print(f"Total Harga         : Rp {total_harga:,}")
print(f"Diskon ({persen_diskon}%)      : Rp {diskon:,.0f}")
print(f"Pajak 11%           : Rp {pajak:,.0f}")

print("-" * 45)
print(f"TOTAL BAYAR         : Rp {total_bayar:,.0f}")
print("=" * 45)

print("      TERIMA KASIH TELAH BELANJA")
print("=" * 45)