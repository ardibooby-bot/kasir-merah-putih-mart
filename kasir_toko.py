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
