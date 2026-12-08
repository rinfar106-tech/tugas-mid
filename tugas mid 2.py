# nama : farid rahman
# Nim  : 22615048
# kelas: B
# Nota Pembelian Paket Praktikum


def buat_nota(produk, jumlah):
    nama, harga = produk
    assert harga >= 0, "Harga tidak boleh negatif"
    assert jumlah > 0, "Jumlah harus positif"

    subtotal = harga * jumlah
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0
    bayar = subtotal - diskon

    print(f"{'Nama Paket':<10}: {nama}")
    print(f"{'Jumlah':<10}: {jumlah:>15}")
    print(f"{'Harga':<10}: Rp{harga:>15,.2f}")
    print(f"{'Subtotal':<10}: Rp{subtotal:>15,.2f}")
    print(f"{'Diskon':<10}: Rp{diskon:>15,.2f}")
    print(f"{'Bayar':<10}: Rp{bayar:>15,.2f}")


# Data uji
uji = [
    (("Paket Kabel", 25000), 5),
    (("Paket Kabel", 25000), 6),
    (("Paket Sensor", 37500.50), 4),
]

for label, (produk, jumlah) in zip("ABC", uji):
    print(f"--- Uji {label} ---")
    buat_nota(produk, jumlah)
    print()


    print("====================================")
    print('  NOTA PEMBELIAN PAKET PRAKTIKUM')
    print("====================================")