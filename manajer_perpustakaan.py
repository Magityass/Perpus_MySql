 def __init__(self, penyimpanan_buku, penyimpanan_petugas=None):
        self.__penyimpanan_buku = penyimpanan_buku
        self.__penyimpanan_petugas = (
            penyimpanan_petugas if penyimpanan_petugas is not None else penyimpanan_buku
        )
        self.__daftar_buku = self.__penyimpanan_buku.muat_semua()
        self.__daftar_petugas = self.__muat_petugas_awal()
