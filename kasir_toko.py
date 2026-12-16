# Prompt awal: "Buat fungsi Python proses transaksi: cek kode & stok, kurangi stok, hitung subtotal & diskon."
# Prompt revisi: "Tambahkan pesan saat jumlah <= 0 dilewati, dan docstring dengan kontrak."
def proses_transaksi(stok: dict, keranjang: list) -> tuple[list, int, int, int]:
    """Memproses keranjang belanja: cek kode dan stok, kurangi stok, hitung total dan diskon.

    Kontrak:
        Parameter   : stok (dict) - stok barang (DIUBAH: stok berkurang);
                      keranjang (list) - daftar tuple (kode, jumlah).
        Return      : (struk, total, diskon, persen) dengan struk berupa list
                      tuple (nama, jumlah, harga, subtotal).
        Prasyarat   : kode pada keranjang sudah huruf besar; jumlah int.
        Kasus batas : kode tidak ada, jumlah <= 0, atau jumlah melebihi stok
                      -> item dilewati dengan pesan dan stok tidak berubah.
                      Keranjang kosong -> struk kosong, total 0.
    """
    struk, total = [], 0
    for kode, qty in keranjang:
        if kode not in stok:
            print(f"Kode '{kode}' tidak ada.")
            continue
        item = stok[kode]
        if qty <= 0:
            print(f"Jumlah '{item['nama']}' harus lebih dari 0.")
            continue
        if qty > item['stok']:
            print(f"Stok '{item['nama']}' kurang ({item['stok']}).")
            continue
        sub = item['harga'] * qty
        item['stok'] -= qty
        struk.append((item['nama'], qty, item['harga'], sub))
        total += sub
    diskon, persen = hitung_diskon(total)
    return struk, total, diskon, persen


# Prompt: "Buat fungsi Python menampilkan tabel stok: Kode, Nama, Harga, Stok."
def tampilkan_stok(stok: dict) -> None:
    """Mencetak tabel stok dengan kolom Kode, Nama, Harga, Stok.

    Kontrak:
        Parameter   : stok (dict) - seperti hasil baca_stok.
        Return      : None (hanya mencetak ke layar).
        Prasyarat   : stok berupa dict.
        Kasus batas : stok kosong -> mencetak "Stok kosong."
    """
    if not stok:
        print("Stok kosong.")
        return
    print(f"\n{'Kode':<6}{'Nama':<18}{'Harga':<9}{'Stok'}")
    print("-" * 40)
    for k, v in stok.items():
        print(f"{k:<6}{v['nama']:<18}{v['harga']:<9}{v['stok']}")



# Prompt: "Buat fungsi Python hitung diskon: 10% jika total>=100000, 5% jika>=50000, else 0%. Return (diskon, persen)."
def hitung_diskon(total: int) -> tuple[int, int]:
    """Menghitung diskon berdasarkan total belanja.

    Kontrak:
        Parameter   : total (int) - total belanja sebelum diskon (rupiah).
        Return      : (diskon, persen); diskon dibulatkan ke bawah.
        Prasyarat   : total berupa bilangan bulat.
        Kasus batas : total >= 100000 -> 10%; total >= 50000 -> 5%;
                      selain itu 0% (termasuk total 0). Nilai pas 50000
                      dan 100000 sudah masuk tingkat diskon.
    """
    persen = 10 if total >= 100000 else (5 if total >= 50000 else 0)
    return int(total * persen / 100), persen
