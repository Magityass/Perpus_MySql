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
