class Petugas:
    def __init__(self, id_petugas, nama, username, password):
        self.__id_petugas = str(id_petugas).strip()
        self.__nama = str(nama).strip()
        self.__username = str(username).strip()
        self.__password = str(password)

    def get_id_petugas(self):
        return self.__id_petugas

    def get_nama(self):
        return self.__nama

    def get_username(self):
        return self.__username

    def cek_password(self, password_input):
        return self.__password == password_input

    def to_dict(self):
        return {
            "id_petugas": self.__id_petugas,
            "nama": self.__nama,
            "username": self.__username,
            "password": self.__password,
        }
