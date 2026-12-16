# Sub-bagian 5A dari proses_transaksi: validasi kode & jumlah, cek ketersediaan stok, kurangi stok item.
def _validasi_dan_potong_item(stok: dict, kode: str, qty: int) -> tuple[str, int, int, int] | None:
    if kode not in stok:
        print(f"Kode '{kode}' tidak ada.")
        return None
    item = stok[kode]
    if qty <= 0:
        print(f"Jumlah '{item['nama']}' harus lebih dari 0.")
        return None
    if qty > item['stok']:
        print(f"Stok '{item['nama']}' kurang ({item['stok']}).")
        return None
    sub = item['harga'] * qty
    item['stok'] -= qty
    return (item['nama'], qty, item['harga'], sub)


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
        baris_struk = _validasi_dan_potong_item(stok, kode, qty)
        if baris_struk is not None:
            struk.append(baris_struk)
            total += baris_struk[3]
    diskon, persen = hitung_diskon(total)
    return struk, total, diskon, persen


# Prompt: "Buat fungsi Python mencetak struk belanja dengan header MERAH PUTIH MART Jl. Padjajaran No. 23 Bandung, daftar item, total, diskon, grand total, dan ucapan terima kasih."
def cetak_struk(struk: list, total: int, diskon: int, persen: int) -> None:
    """Mencetak struk belanja.

    Kontrak:
        Parameter   : struk (list) - tuple (nama, jumlah, harga, subtotal);
                      total, diskon, persen (int) - dari proses_transaksi.
        Return      : None (hanya mencetak ke layar).
        Prasyarat   : nilai berasal dari proses_transaksi.
        Kasus batas : struk kosong -> mencetak "Tidak ada item." tanpa
                      total. Nama barang lebih dari 16 karakter membuat
                      kolom tidak rata (tidak memengaruhi nilai).
    """
    print("\n" + "=" * 44)
    print("            MERAH PUTIH MART")
    print("       Jl. Rinjani  No. 23 Malang")
    print("=" * 44)
    if not struk:
        print("Tidak ada item.")
        print("=" * 44)
        return
    for n, q, h, s in struk:
        print(f"{n:<16} {q} x {h:<7} = {s}")
    print("-" * 44)
    print(f"{'Total':<28}{total}")
    print(f"{'Diskon (' + str(persen) + '%)':<28}-{diskon}")
    print(f"{'Grand Total':<28}{total - diskon}")
    print("=" * 44)
    print("     Terima kasih telah berbelanja!")
    print("=" * 44)




