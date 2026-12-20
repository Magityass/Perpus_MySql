from aplikasi_perpustakaan import AplikasiPerpustakaan
from config import DB_CONFIG
from manajer_perpustakaan import ManajerPerpustakaan
from penyimpanan_mysql import PenyimpananMysql

if __name__ == "__main__":
    penyimpanan = PenyimpananMysql(DB_CONFIG)

    try:
        manajer = ManajerPerpustakaan(penyimpanan)
        aplikasi = AplikasiPerpustakaan(manajer)
        aplikasi.jalankan()
    finally:
        penyimpanan.tutup_koneksi()
