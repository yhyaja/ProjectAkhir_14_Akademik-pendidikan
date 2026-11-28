# PERPUSTAKAAN: urusan buku, pinjam, kembali, dan riwayat

from bantuan import input_angka, input_teks, pilih_menu
from data import HURUF_KODE, KATEGORI, akun, buku


# Memilih kategori dari daftar, hanya bisa yang ada di KATEGORI
def pilih_kategori():
    menu = "\nJenis Kategori"
    nomor = 1
    for nama in KATEGORI:
        menu += (
            "\n" + str(nomor) + ". " + nama + " (kode " + HURUF_KODE[nomor - 1] + ")"
        )
        nomor += 1
    pilih = pilih_menu(menu, len(KATEGORI))
    return KATEGORI[int(pilih) - 1]


# Membuat kode otomatis, pakai nomor terkecil yang masih kosong
def buat_kode(kategori):
    huruf = HURUF_KODE[KATEGORI.index(kategori)]
    angka = 1
    while huruf + str(angka).zfill(2) in buku:
        angka += 1
    return huruf + str(angka).zfill(2)


# Menampilkan buku dalam bentuk tabel
def tampil_tabel(daftar_kode):
    # lebar kolom judul mengikuti judul paling panjang
    lebar = len("Judul")
    for kode in daftar_kode:
        if len(buku[kode]["judul"]) > lebar:
            lebar = len(buku[kode]["judul"])
    garis = "+------+-" + "-" * lebar + "-+-------------+------+"
    print(garis)
    print("| Kode |", "Judul".ljust(lebar), "| Kategori    | Stok |")
    print(garis)
    for kode in daftar_kode:
        data = buku[kode]
        print(
            "|",
            kode.ljust(4),
            "|",
            data["judul"].ljust(lebar),
            "|",
            data["kategori"].ljust(11),
            "|",
            str(data["stok"]).ljust(4),
            "|",
        )
    print(garis)


# Menampilkan semua buku
def lihat_buku():
    print("\nDaftar Buku")
    kategori = set()
    tampil_tabel(sorted(buku))
    for kode in buku:
        kategori.add(buku[kode]["kategori"])
    print("Kategori yang ada:", ", ".join(kategori))


# Mencari buku dari judul atau kategori
def cari_buku():
    kata = input_teks("Judul / kategori yang dicari: ", True).lower()
    hasil = []
    for kode in sorted(buku):
        data = buku[kode]
        if kata in data["judul"].lower() or kata in data["kategori"].lower():
            hasil.append(kode)
    if len(hasil) == 0:
        print("Bukunya gak ada")
    else:
        tampil_tabel(hasil)


# Admin: menambah buku
def tambah_buku():
    kategori = pilih_kategori()
    judul = input_teks("Judul: ", True)
    stok = input_angka("Stok: ")
    # kode dibuat otomatis sesuai kategori
    kode = buat_kode(kategori)
    buku[kode] = {"judul": judul, "kategori": kategori, "stok": stok}
    print("Buku berhasil ditambah dengan kode", kode)


# Admin: mengubah judul, stok, atau kategori buku
def ubah_buku():
    lihat_buku()
    kode = input_teks("Kode buku: ").upper()
    if kode not in buku:
        print("Kode gak ditemukan")
        return
    data = buku[kode]
    while True:
        menu = "\nUbah Buku " + kode
        menu += "\nJudul    : " + data["judul"]
        menu += "\nStok     : " + str(data["stok"])
        menu += "\nKategori : " + data["kategori"]
        menu += "\n1. Ubah judul\n2. Ubah stok\n3. Ubah kategori\n4. Kembali"
        pilih = pilih_menu(menu, 4)
        if pilih == "1":
            data["judul"] = input_teks("Judul baru: ", True)
            print("Judul sudah diubah")
        elif pilih == "2":
            data["stok"] = input_angka("Stok baru (yang ada di rak): ")
            print("Stok sudah diubah")
        elif pilih == "3":
            kategori = pilih_kategori()
            if kategori == data["kategori"]:
                print("Kategorinya masih sama")
            else:
                # ganti kategori berarti huruf kodenya juga ganti
                kode_baru = buat_kode(kategori)
                data["kategori"] = kategori
                buku[kode_baru] = data
                del buku[kode]
                # kode di daftar pinjaman user ikut diganti
                for id_user in akun:
                    pinjam = akun[id_user].get("pinjam", [])
                    if kode in pinjam:
                        pinjam.remove(kode)
                        pinjam.append(kode_baru)
                kode = kode_baru
                print("Kategori sudah diubah, kode jadi", kode)
        elif pilih == "4":
            break


# Admin: menghapus buku
def hapus_buku():
    lihat_buku()
    kode = input_teks("Kode buku yang dihapus: ").upper()
    if kode not in buku:
        print("Kode gak ditemukan")
        return
    # cek dulu ada yang pinjam atau tidak
    for id_user in akun:
        if kode in akun[id_user].get("pinjam", []):
            print("Gak bisa dihapus, bukunya masih dipinjam")
            return
    del buku[kode]
    print("Buku sudah dihapus")


# User: meminjam buku
def pinjam_buku(user):
    if len(user["pinjam"]) >= 3:
        print("Maksimal pinjam 3 buku")
        return
    lihat_buku()
    kode = input_teks("Kode buku yang dipinjam: ").upper()
    if kode not in buku:
        print("Kode gak ditemukan")
    elif kode in user["pinjam"]:
        print("Buku ini sudah kamu pinjam")
    elif buku[kode]["stok"] == 0:
        print("Stoknya habis")
    else:
        # stok berkurang, buku dicatat ke user
        buku[kode]["stok"] -= 1
        user["pinjam"].append(kode)
        user["riwayat"].append(("Pinjam", buku[kode]["judul"]))
        print("Berhasil dipinjam, batas waktunya 7 hari")


# User: mengembalikan buku dan hitung denda
def kembalikan_buku(user):
    if len(user["pinjam"]) == 0:
        print("Kamu gak punya pinjaman")
        return
    for kode in user["pinjam"]:
        print(kode, "-", buku[kode]["judul"])
    kode = input_teks("Kode buku yang dikembalikan: ").upper()
    if kode not in user["pinjam"]:
        print("Kamu gak pinjam buku itu")
        return
    hari = input_angka("Sudah dipinjam berapa hari: ")
    # telat lebih dari 7 hari, denda 1000 per hari
    if hari > 7:
        print("Kamu telat, dendanya Rp", (hari - 7) * 1000)
    buku[kode]["stok"] += 1
    user["pinjam"].remove(kode)
    user["riwayat"].append(("Kembali", buku[kode]["judul"]))
    print("Buku sudah dikembalikan")


# User: riwayat peminjaman
def lihat_riwayat(user):
    if len(user["riwayat"]) == 0:
        print("Belum ada riwayat")
    urutan = 1
    for status, judul in user["riwayat"]:
        print(urutan, ".", status, "-", judul)
        urutan += 1
