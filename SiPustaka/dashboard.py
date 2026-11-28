# DASHBOARD menu admin dan menu user

from data import akun
from bantuan import pilih_menu
from pengguna import profil, ganti_password_user, hapus_user, lihat_peminjaman
from perpustakaan import lihat_buku, cari_buku, tambah_buku, ubah_buku, hapus_buku, pinjam_buku, kembalikan_buku, lihat_riwayat

# Dashboard admin
def menu_admin():
    while True:
        menu = "\nDashboard Admin (ID 0000)\n"
        menu += "1. Lihat buku\n2. Tambah buku\n3. Ubah buku\n4. Hapus buku\n"
        menu += "5. Lihat user dan peminjaman\n6. Ganti password user\n"
        menu += "7. Hapus akun user\n0. Logout"
        pilih = pilih_menu(menu, 7, True)
        if pilih == "1":
            lihat_buku()
        elif pilih == "2":
            tambah_buku()
        elif pilih == "3":
            ubah_buku()
        elif pilih == "4":
            hapus_buku()
        elif pilih == "5":
            lihat_peminjaman()
        elif pilih == "6":
            ganti_password_user()
        elif pilih == "7":
            hapus_user()
        elif pilih == "0":
            break

# Dashboard user
def menu_user(id_user):
    user = akun[id_user]
    while True:
        menu = "\nDashboard User\nHalo, " + user["username"] + " | ID: " + id_user + "\n"
        menu += "1. Lihat buku\n2. Cari buku\n3. Pinjam buku\n"
        menu += "4. Kembalikan buku\n5. Riwayat\n6. Profil\n0. Logout"
        pilih = pilih_menu(menu, 6, True)
        if pilih == "1":
            lihat_buku()
        elif pilih == "2":
            cari_buku()
        elif pilih == "3":
            pinjam_buku(user)
        elif pilih == "4":
            kembalikan_buku(user)
        elif pilih == "5":
            lihat_riwayat(user)
        elif pilih == "6":
            profil(id_user)
        elif pilih == "0":
            break