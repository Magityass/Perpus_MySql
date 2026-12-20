class ManajerPerpustakaan:
    def __init__(self, penyimpanan_buku, penyimpanan_petugas=None):
        self.__penyimpanan_buku = penyimpanan_buku
        self.__penyimpanan_petugas = (
            penyimpanan_petugas if penyimpanan_petugas is not None else penyimpanan_buku
        )
        self.__daftar_buku = self.__penyimpanan_buku.muat_semua()
        self.__daftar_petugas = self.__muat_petugas_awal()
        self.__petugas_aktif = None

    def __muat_petugas_awal(self):
        if hasattr(self.__penyimpanan_petugas, "muat_semua_petugas"):
            return self.__penyimpanan_petugas.muat_semua_petugas()
        if hasattr(self.__penyimpanan_petugas, "muat_semua"):
            return self.__penyimpanan_petugas.muat_semua()
        return {}

    def login(self, username, password):
        bersih = username.strip()
        petugas = self.__daftar_petugas.get(bersih)

        if petugas is None and hasattr(
            self.__penyimpanan_petugas, "cari_petugas_by_username"
        ):
            petugas = self.__penyimpanan_petugas.cari_petugas_by_username(bersih)
            if petugas is not None:
                self.__daftar_petugas[bersih] = petugas

        if petugas is not None and petugas.cek_password(password):
            self.__petugas_aktif = petugas
            return petugas
        return None

    def get_petugas_aktif(self):
        return self.__petugas_aktif

    def set_petugas_aktif(self, petugas):
        self.__petugas_aktif = petugas

    def __ambil_id_petugas(self, id_petugas=None):
        if id_petugas is not None:
            return id_petugas
        if self.__petugas_aktif is None:
            return None
        if hasattr(self.__petugas_aktif, "get_id_petugas"):
            return self.__petugas_aktif.get_id_petugas()
        return getattr(self.__petugas_aktif, "id_petugas", None)

    def tambah_buku(self, buku, id_petugas=None):
        kode = buku.get_kode_buku()
        if kode in self.__daftar_buku:
            return False
        self.__daftar_buku[kode] = buku
        id_aktif = self.__ambil_id_petugas(id_petugas)

        if hasattr(self.__penyimpanan_buku, "tambah_buku_db"):
            self.__penyimpanan_buku.tambah_buku_db(buku, id_petugas=id_aktif)
        else:
            self.__penyimpanan_buku.simpan_semua(self.__daftar_buku)
        return True

    def cari_buku(self, kode_buku):
        return self.__daftar_buku.get(kode_buku.strip().upper())

    def perbarui_buku(
        self, kode_buku, judul, penulis, penerbit, tahun, stok, id_petugas=None
    ):
        kode = kode_buku.strip().upper()
        buku = self.__daftar_buku.get(kode)
        if buku is None:
            return False

        buku.perbarui_detail(judul, penulis, penerbit, tahun, stok)
        id_aktif = self.__ambil_id_petugas(id_petugas)

        if hasattr(self.__penyimpanan_buku, "perbarui_buku_db"):
            self.__penyimpanan_buku.perbarui_buku_db(buku, id_petugas=id_aktif)
        else:
            self.__penyimpanan_buku.simpan_semua(self.__daftar_buku)
        return True

    def hapus_buku(self, kode_buku, id_petugas=None):
        kode = kode_buku.strip().upper()
        if kode not in self.__daftar_buku:
            return False

        del self.__daftar_buku[kode]
        id_aktif = self.__ambil_id_petugas(id_petugas)

        if hasattr(self.__penyimpanan_buku, "hapus_buku_db"):
            self.__penyimpanan_buku.hapus_buku_db(kode, id_petugas=id_aktif)
        else:
            self.__penyimpanan_buku.simpan_semua(self.__daftar_buku)
        return True

    def get_semua_buku(self):
        return list(self.__daftar_buku.values())
