from buku import Buku


class AplikasiPerpustakaan:
    def __init__(self, manajer):
        self.__manajer = manajer
        self.__petugas_aktif = None

    def jalankan(self):
        print("=== SISTEM MANAJEMEN PERPUSTAKAAN ===")
        if not self.menu_login():
            print("Login gagal 3 kali. Program dihentikan.")
            return

        while True:
            self.tampilkan_menu()
            pilihan = input("Pilih menu (1-6): ").strip()

            if pilihan == "1":
                self.menu_tambah()
            elif pilihan == "2":
                self.menu_tampilkan_semua()
            elif pilihan == "3":
                self.menu_cari()
            elif pilihan == "4":
                self.menu_perbarui()
            elif pilihan == "5":
                self.menu_hapus()
            elif pilihan == "6":
                print("Keluar dari aplikasi. Sampai jumpa!")
                break
            else:
                print("Pilihan tidak valid. Silakan pilih angka 1-6.")

    def menu_login(self):
        percobaan = 0
        while percobaan < 3:
            print("\n--- LOGIN PETUGAS ---")
            username = input("Username : ").strip()
            password = input("Password : ").strip()

            petugas = self.__manajer.login(username, password)
            if petugas is not None:
                self.__petugas_aktif = petugas
                print(f"Login berhasil! Selamat datang, {petugas.get_nama()}.")
                return True

            percobaan += 1
            print(f"Username atau password salah. Sisa percobaan: {3 - percobaan}")

        return False

    def tampilkan_menu(self):
        print(f"\n=== MENU UTAMA (Petugas: {self.__petugas_aktif.get_nama()}) ===")
        print("1. Tambah Data Buku")
        print("2. Tampilkan Semua Buku")
        print("3. Cari Buku (berdasarkan Kode)")
        print("4. Perbarui Data Buku")
        print("5. Hapus Data Buku")
        print("6. Keluar")

    def __cetak_tabel(self, daftar):
        garis = "-" * 102
        print(garis)
        print(
            f"| {'No':<3} | {'Kode':<10} | {'Judul':<28} | "
            f"{'Penulis':<20} | {'Penerbit':<18} | {'Tahun':<5} | {'Stok':<4} |"
        )
        print(garis)

        for i, b in enumerate(daftar, start=1):
            print(
                f"| {i:<3} | {str(b.get_kode_buku()):<10} | "
                f"{str(b.get_judul())[:28]:<28} | {str(b.get_penulis())[:20]:<20} | "
                f"{str(b.get_penerbit())[:18]:<18} | {str(b.get_tahun_terbit()):>5} | "
                f"{str(b.get_stok()):>4} |"
            )

        print(garis)

    def __tampilkan_daftar_jika_ada(self):
        daftar = self.__manajer.get_semua_buku()
        if not daftar:
            print("Belum ada data buku tersimpan.")
            return False
        self.__cetak_tabel(daftar)
        return True
        
    def menu_tambah(self):
        print("\n--- TAMBAH DATA BUKU ---")
        kode = input("Kode Buku    : ").strip()
        if not kode:
            print("Kode buku tidak boleh kosong.")
            return

        if self.__manajer.cari_buku(kode) is not None:
            print(f"Gagal! Buku dengan kode '{kode.upper()}' sudah terdaftar.")
            return

        judul = input("Judul Buku   : ").strip()
        penulis = input("Penulis      : ").strip()
        penerbit = input("Penerbit     : ").strip()

        try:
            tahun = int(input("Tahun Terbit : ").strip())
            stok = int(input("Jumlah Stok  : ").strip())
        except ValueError:
            print("Gagal! Tahun terbit dan stok harus berupa angka.")
            return

        buku_baru = Buku(kode, judul, penulis, penerbit, tahun, stok)
        if self.__manajer.tambah_buku(buku_baru):
            print("Data buku berhasil ditambahkan dan disimpan.")
        else:
            print("Gagal menambahkan data buku.")

    def menu_tampilkan_semua(self):
        print("\n--- DAFTAR KOLEKSI BUKU ---")
        self.__tampilkan_daftar_jika_ada()

    def menu_cari(self):
        print("\n--- CARI DATA BUKU ---")
        kode = input("Masukkan Kode Buku: ").strip()
        buku = self.__manajer.cari_buku(kode)

        if buku is None:
            print(f"Buku dengan kode '{kode.upper()}' tidak ditemukan.")
            return

        garis = "-" * 49
        print(garis)
        print(f"| {'Kode Buku':<12} : {str(buku.get_kode_buku()):<30} |")
        print(f"| {'Judul':<12} : {str(buku.get_judul()):<30} |")
        print(f"| {'Penulis':<12} : {str(buku.get_penulis()):<30} |")
        print(f"| {'Penerbit':<12} : {str(buku.get_penerbit()):<30} |")
        print(f"| {'Tahun Terbit':<12} : {str(buku.get_tahun_terbit()):<30} |")
        print(f"| {'Stok':<12} : {str(buku.get_stok()):<30} |")
        print(garis)

    def menu_perbarui(self):
        print("\n--- PERBARUI DATA BUKU ---")
        if not self.__tampilkan_daftar_jika_ada():
            return

        kode = input("Masukkan Kode Buku yang akan diperbarui: ").strip()
        buku = self.__manajer.cari_buku(kode)
        if buku is None:
            print(f"Buku dengan kode '{kode.upper()}' tidak ditemukan.")
            return

        print(
            f"Data saat ini -> Judul: {buku.get_judul()}, Penulis: {buku.get_penulis()}, "
            f"Penerbit: {buku.get_penerbit()}, Tahun: {buku.get_tahun_terbit()}, Stok: {buku.get_stok()}"
        )
        judul = input("Judul Baru        : ").strip()
        penulis = input("Penulis Baru      : ").strip()
        penerbit = input("Penerbit Baru     : ").strip()

        try:
            tahun = int(input("Tahun Terbit Baru : ").strip())
            stok = int(input("Stok Baru         : ").strip())
        except ValueError:
            print("Gagal! Tahun terbit dan stok harus berupa angka.")
            return

        if self.__manajer.perbarui_buku(kode, judul, penulis, penerbit, tahun, stok):
            print("Data buku berhasil diperbarui.")
        else:
            print("Gagal memperbarui data buku.")

    def menu_hapus(self):
        print("\n--- HAPUS DATA BUKU ---")
        if not self.__tampilkan_daftar_jika_ada():
            return

        kode = input("Masukkan Kode Buku yang akan dihapus: ").strip()
        buku = self.__manajer.cari_buku(kode)
        if buku is None:
            print(f"Buku dengan kode '{kode.upper()}' tidak ditemukan.")
            return

        print(
            f"Buku ditemukan: [{buku.get_kode_buku()}] {buku.get_judul()} - {buku.get_penulis()}"
        )
        if input("Yakin ingin menghapus buku ini? (y/n): ").strip().lower() == "y":
            if self.__manajer.hapus_buku(kode):
                print("Data buku berhasil dihapus.")
        else:
            print("Penghapusan dibatalkan.")
