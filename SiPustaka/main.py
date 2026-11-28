# FILE UTAMA: login dan menu awal
from bantuan import input_teks, pilih_menu
from dashboard import menu_admin, menu_user
from data import akun
from pengguna import cari_id, daftar


# Login username atau ID, password salah max 3
def masuk():
    print("\nMasuk")
    nama = input_teks("Username / ID: ")
    if nama in akun:
        id_user = nama
    else:
        id_user = cari_id(nama)
    if id_user is None:
        print("Akun tidak ditemukan")
        return
    # input ulang password
    for sisa in range(2, -1, -1):
        password = input_teks("Password: ")
        if akun[id_user]["password"] == password:
            if akun[id_user]["role"] == "admin":
                menu_admin()
            else:
                menu_user(id_user)
            return
        print("Password salah, sisa kesempatan:", sisa)
    print("Kembali ke menu awal")


# Menu awal
def main():
    while True:
        pilih = pilih_menu(
            "\nSelamat datang di SiPustaka\n1. Masuk\n2. Daftar\n0. Keluar", 2, True
        )
        if pilih == "1":
            masuk()
        elif pilih == "2":
            daftar()
        elif pilih == "0":
            break
    print("Program selesai, makasih!")


main()