import mysql.connector

from buku import Buku
from petugas import Petugas


class PenyimpananMysql:
    def __init__(self, db_config):
        self.db_config = db_config
        self.koneksi = mysql.connector.connect(
            host=self.db_config["host"],
            port=self.db_config.get("port", 3306),
            user=self.db_config["user"],
            password=self.db_config["password"],
            database=self.db_config["database"],
        )

    def cek_koneksi(self):
        if not self.koneksi.is_connected():
            self.koneksi = mysql.connector.connect(
                host=self.db_config["host"],
                port=self.db_config.get("port", 3306),
                user=self.db_config["user"],
                password=self.db_config["password"],
                database=self.db_config["database"],
            )

    # ---------------- BUKU ----------------

    def muat_semua(self):
        self.cek_koneksi()
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute(
            "SELECT kode_buku, judul, penulis, penerbit, tahun_terbit, stok FROM buku ORDER BY kode_buku ASC"
        )
        rows = cursor.fetchall()
        cursor.close()

        daftar_buku = {}
        for row in rows:
            buku = Buku(
                row["kode_buku"],
                row["judul"],
                row["penulis"],
                row.get("penerbit") or "-",
                int(row["tahun_terbit"]),
                int(row["stok"]),
            )
            daftar_buku[buku.get_kode_buku()] = buku
        return daftar_buku

    def cari_buku_db(self, kode_buku):
        self.cek_koneksi()
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute(
            "SELECT kode_buku, judul, penulis, penerbit, tahun_terbit, stok FROM buku WHERE kode_buku = %s",
            (kode_buku.strip().upper(),),
        )
        row = cursor.fetchone()
        cursor.close()

        if row is None:
            return None

        return Buku(
            row["kode_buku"],
            row["judul"],
            row["penulis"],
            row.get("penerbit") or "-",
            int(row["tahun_terbit"]),
            int(row["stok"]),
        )

    def tambah_buku_db(self, buku, id_petugas=None):
        self.cek_koneksi()
        cursor = self.koneksi.cursor()
        data = buku.to_dict()
        query = """
            INSERT INTO buku (kode_buku, judul, penulis, penerbit, tahun_terbit, stok)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        cursor.execute(
            query,
            (
                data["kode_buku"],
                data["judul"],
                data["penulis"],
                data["penerbit"],
                data["tahun_terbit"],
                data["stok"],
            ),
        )
        self.koneksi.commit()
        cursor.close()

        if id_petugas:
            self.catat_log(id_petugas, data["kode_buku"], "TAMBAH")

    def perbarui_buku_db(self, buku, id_petugas=None):
        self.cek_koneksi()
        cursor = self.koneksi.cursor()
        data = buku.to_dict()
        query = """
            UPDATE buku
            SET judul = %s, penulis = %s, penerbit = %s, tahun_terbit = %s, stok = %s
            WHERE kode_buku = %s
        """
        cursor.execute(
            query,
            (
                data["judul"],
                data["penulis"],
                data["penerbit"],
                data["tahun_terbit"],
                data["stok"],
                data["kode_buku"],
            ),
        )
        self.koneksi.commit()
        cursor.close()

        if id_petugas:
            self.catat_log(id_petugas, data["kode_buku"], "PERBARUI")

    def hapus_buku_db(self, kode_buku, id_petugas=None):
        kode_bersih = kode_buku.strip().upper()
        self.cek_koneksi()
        cursor = self.koneksi.cursor()
        cursor.execute(
            "DELETE FROM buku WHERE kode_buku = %s",
            (kode_bersih,),
        )
        self.koneksi.commit()
        cursor.close()

        if id_petugas:
            self.catat_log(id_petugas, kode_bersih, "HAPUS")

    def simpan_semua(self, daftar_buku, id_petugas=None):
        self.cek_koneksi()
        cursor = self.koneksi.cursor()
        query = """
            INSERT INTO buku (kode_buku, judul, penulis, penerbit, tahun_terbit, stok)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                judul = VALUES(judul),
                penulis = VALUES(penulis),
                penerbit = VALUES(penerbit),
                tahun_terbit = VALUES(tahun_terbit),
                stok = VALUES(stok)
        """
        for buku in daftar_buku.values():
            data = buku.to_dict()
            cursor.execute(
                query,
                (
                    data["kode_buku"],
                    data["judul"],
                    data["penulis"],
                    data["penerbit"],
                    data["tahun_terbit"],
                    data["stok"],
                ),
            )
            if id_petugas:
                self.catat_log(id_petugas, data["kode_buku"], "SIMPAN_SEMUA")
        self.koneksi.commit()
        cursor.close()

    # ---------------- PETUGAS & LOG ----------------

    def muat_semua_petugas(self):
        self.cek_koneksi()
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute("SELECT id_petugas, nama, username, password FROM petugas")
        rows = cursor.fetchall()
        cursor.close()

        daftar_petugas = {}
        for row in rows:
            petugas = Petugas(
                row["id_petugas"],
                row["nama"],
                row["username"],
                row["password"],
            )
            daftar_petugas[row["username"]] = petugas
        return daftar_petugas

    def cari_petugas_by_username(self, username):
        self.cek_koneksi()
        cursor = self.koneksi.cursor(dictionary=True)
        cursor.execute(
            "SELECT id_petugas, nama, username, password FROM petugas WHERE username = %s",
            (username.strip(),),
        )
        row = cursor.fetchone()
        cursor.close()

        if row is None:
            return None

        return Petugas(
            row["id_petugas"],
            row["nama"],
            row["username"],
            row["password"],
        )

    def catat_log(self, id_petugas, kode_buku, jenis_transaksi):
        self.cek_koneksi()
        cursor = self.koneksi.cursor()
        query = """
            INSERT INTO log_aktivitas (id_petugas, kode_buku, jenis_transaksi, waktu_transaksi)
            VALUES (%s, %s, %s, NOW())
        """
        cursor.execute(query, (id_petugas, kode_buku.strip().upper(), jenis_transaksi))
        self.koneksi.commit()
        cursor.close()

    def ambil_semua_log(self):
        self.cek_koneksi()
        cursor = self.koneksi.cursor(dictionary=True)
        query = """
            SELECT l.id_log, l.id_petugas, p.nama AS nama_petugas,
                   l.kode_buku, l.jenis_transaksi, l.waktu_transaksi
            FROM log_aktivitas l
            LEFT JOIN petugas p ON l.id_petugas = p.id_petugas
            ORDER BY l.id_log DESC
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        cursor.close()
        return rows

    def tutup_koneksi(self):
        if self.koneksi.is_connected():
            self.koneksi.close()
