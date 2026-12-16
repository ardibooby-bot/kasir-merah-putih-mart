# Prompt awal: "Buat fungsi Python membaca file stok format: kode,nama,harga,stok. Return dict atau None."
# Prompt revisi: "Perbaiki baca_stok: baris rusak/negatif/kode ganda dilewati dengan peringatan (jangan menggagalkan seluruh file), kode jadi huruf besar, file kosong return {}, None hanya jika file tidak bisa dibuka. Tambahkan docstring dan kontrak."
def baca_stok(nama_file: str) -> dict | None:
    """Membaca berkas stok berformat kode,nama,harga,stok.

    Kontrak:
        Parameter   : nama_file (str) - path berkas teks.
        Return      : dict {KODE: {'nama': str, 'harga': int, 'stok': int}};
                      {} jika berkas tidak berisi data valid;
                      None jika berkas tidak dapat dibuka atau dibaca.
        Prasyarat   : nama_file berupa string.
        Kasus batas : baris kosong dan komentar (#) diabaikan. Baris rusak
                      (kolom bukan 4, harga/stok bukan bilangan bulat,
                      nilai negatif, kode atau nama kosong, kode ganda)
                      dilewati dengan peringatan, baris lain tetap dibaca.
                      Kode dijadikan huruf besar.
    """
    try:
        with open(nama_file, 'r', encoding='utf-8') as f:
            semua_baris = f.readlines()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error: {e}")
        return None

    stok = {}
    for no, mentah in enumerate(semua_baris, start=1):
        b = mentah.strip()
        if not b or b.startswith('#'):
            continue
        p = [x.strip() for x in b.split(',')]
        if len(p) != 4:
            print(f"Peringatan: baris {no} dilewati (kolom harus 4).")
            continue
        kode, nama, harga_teks, stok_teks = p
        kode = kode.upper()
        if not kode or not nama:
            print(f"Peringatan: baris {no} dilewati (kode/nama kosong).")
            continue
        try:
            harga, jumlah = int(harga_teks), int(stok_teks)
        except ValueError:
            print(f"Peringatan: baris {no} dilewati (harga/stok bukan angka).")
            continue
        if harga < 0 or jumlah < 0:
            print(f"Peringatan: baris {no} dilewati (nilai negatif).")
            continue
        if kode in stok:
            print(f"Peringatan: baris {no} dilewati (kode {kode} ganda).")
            continue
        stok[kode] = {'nama': nama, 'harga': harga, 'stok': jumlah}
    return stok



# Prompt awal: "Buat fungsi Python menyimpan dictionary stok ke file teks, return bool."
# Prompt revisi: "Perbaiki simpan_stok: koma pada nama barang diganti spasi agar berkas tidak rusak, tangkap OSError saja. Tambahkan docstring dan kontrak."
def simpan_stok(stok: dict, nama_file: str) -> bool:
    """Menyimpan dictionary stok ke berkas teks berformat kode,nama,harga,stok.

    Kontrak:
        Parameter   : stok (dict) - struktur seperti hasil baca_stok;
                      nama_file (str) - path berkas tujuan.
        Return      : True jika berhasil menulis, False jika gagal.
        Prasyarat   : setiap nilai stok memiliki kunci nama, harga, stok.
        Kasus batas : stok kosong tetap menulis baris judul saja; koma pada
                      nama diganti spasi; folder tujuan tidak ada -> False.
    """
    try:
        with open(nama_file, 'w', encoding='utf-8') as f:
            f.write("# kode,nama,harga,stok\n")
            for k, v in stok.items():
                nama = v['nama'].replace(',', ' ')
                f.write(f"{k},{nama},{v['harga']},{v['stok']}\n")
        return True
    except OSError as e:
        print(f"Error: {e}")
        return False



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
