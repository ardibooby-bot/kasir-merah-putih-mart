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
