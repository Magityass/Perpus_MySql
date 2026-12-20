import mysql.connector


class KoneksiSql:
    def __init__(self, db_config):
        self.db_config = db_config
        self.koneksi = mysql.connector.connect(
            host=self.db_config["host"],
            port=self.db_config.get("port", 3306),
            user=self.db_config["user"],
            password=self.db_config["password"],
            database=self.db_config["database"],
        )