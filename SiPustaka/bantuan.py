# BANTUAN: urusan input dan pilihan menu

from data import HURUF_ANGKA

# Input aman, program tidak berhenti
def tanya(pesan):
    try:
        return input(pesan).strip()
    except (KeyboardInterrupt, EOFError):
        print("\nInput tidak valid")
        return ""

# Input teks, menolak kosong dan simbol
def input_teks(pesan, boleh_spasi=False):
    boleh = HURUF_ANGKA
    if boleh_spasi:
        boleh += " "
    while True:
        teks = tanya(pesan)
        valid = teks != ""
        # cek satu per satu karakternya
        for huruf in teks:
            if huruf not in boleh:
                valid = False
        if valid:
            return teks
        print("Tidak boleh kosong atau pakai simbol")

# Input angka 0 ke atas
def input_angka(pesan):
    while True:
        try:
            angka = int(tanya(pesan))
            if angka >= 0:
                return angka
            print("Angkanya gak boleh minus")
        except ValueError:
            print("Harus diisi angka ya")

# Menampilkan menu, kalau pilihan salah cukup tanya ulang
# ada_nol=True berarti angka 0 juga boleh dipilih (untuk keluar / logout)
def pilih_menu(menu, jumlah, ada_nol=False):
    print(menu)
    while True:
        pilih = tanya("Pilih: ")
        if ada_nol and pilih == "0":
            return pilih
        for angka in range(1, jumlah + 1):
            if pilih == str(angka):
                return pilih
        print("Pilihan gak ada")