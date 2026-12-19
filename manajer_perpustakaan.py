 def __init__(self, penyimpanan_buku, penyimpanan_petugas=None):
        self.__penyimpanan_buku = penyimpanan_buku
        self.__penyimpanan_petugas = (
            penyimpanan_petugas if penyimpanan_petugas is not None else penyimpanan_buku
        )
        self.__daftar_buku = self.__penyimpanan_buku.muat_semua()
        self.__daftar_petugas = self.__muat_petugas_awal()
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
            return petugas
        return None
