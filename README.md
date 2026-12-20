## 📁 Struktur Proyek

```text
Perpus_MySql/
│
├── aplikasi_perpustakaan.py   # Antarmuka dan menu CLI
├── buku.py                    # Model data Buku
├── config.py                  # Konfigurasi database
├── database.sql               # Skema dan data awal database
├── main.py                    # Entry point aplikasi
├── manajer_perpustakaan.py    # Logika bisnis aplikasi
├── petugas.py                 # Model data Petugas
└── penyimpanan_mysql.py       # Query database dan pencatatan log
```

## ⚙️ Instalasi dan Konfigurasi

### 1. Clone Repository

```bash
git clone <https://github.com/Magityass/Perpus_MySql>
cd Perpus_MySql
```

### 2. Instal Python

Pastikan Python 3 sudah terinstal pada sistem.

Periksa instalasi:

**Windows:**
```powershell
python --version
```

**Linux:**
```bash
python3 --version
```

### 3. Instal Dependensi

**Windows:**
```powershell
python -m pip install mysql-connector-python
```

**Linux:**
```bash
python3 -m pip install mysql-connector-python
```

### 4. Instal dan Jalankan Database Server

Pastikan MySQL atau MariaDB sudah terinstal dan berjalan.

**Windows:**

1. Instal MySQL Server melalui [MySQL Installer](https://dev.mysql.com/downloads/installer/).
2. Jalankan service MySQL melalui Services Windows atau MySQL Workbench.
3. Pastikan port database menggunakan `3306`.

**Linux (Arch Linux):**

```bash
sudo pacman -S mariadb
sudo mariadb-install-db --user=mysql --basedir=/usr --datadir=/var/lib/mysql
sudo systemctl enable --now mariadb
```

Untuk Ubuntu/Debian:

```bash
sudo apt install mariadb-server
sudo systemctl enable --now mariadb
```

### 5. Import Database

Import file `database.sql` untuk membuat database, tabel, dan data awal.

**Windows (PowerShell):**

```powershell
Get-Content .\database.sql | mysql -u root -p
```

**Linux:**

```bash
sudo mysql < database.sql
```

### 6. Buat User Database

Buat akun khusus aplikasi dan berikan hak akses ke database.

Jalankan melalui MySQL:

```sql
CREATE USER IF NOT EXISTS 'perpus_client'@'localhost' IDENTIFIED BY '123';
CREATE USER IF NOT EXISTS 'perpus_client'@'127.0.0.1' IDENTIFIED BY '123';

GRANT ALL PRIVILEGES ON db_perpustakaan.* TO 'perpus_client'@'localhost';
GRANT ALL PRIVILEGES ON db_perpustakaan.* TO 'perpus_client'@'127.0.0.1';

FLUSH PRIVILEGES;
```

### 7. Konfigurasi Koneksi Database

Sesuaikan konfigurasi pada file `config.py`:

```python
DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "perpus_client",
    "password": "123",
    "database": "db_perpustakaan",
}
```

Pastikan konfigurasi sesuai dengan akun dan server database yang digunakan.

### 8. Jalankan Aplikasi

**Windows:**

```powershell
python main.py
```

**Linux:**

```bash
python3 main.py
```

## 🗄️ Verifikasi Database

Untuk memastikan database berhasil dibuat:

```sql
SHOW TABLES;
```

Untuk melihat riwayat aktivitas:

```sql
SELECT *
FROM log_aktivitas
ORDER BY id_log DESC
LIMIT 10;
```

Database juga dapat dikelola menggunakan aplikasi GUI seperti [DBeaver](https://dbeaver.io/).