CREATE DATABASE IF NOT EXISTS db_perpustakaan;
USE db_perpustakaan;

CREATE TABLE IF NOT EXISTS petugas (
    id_petugas VARCHAR(20) NOT NULL,
    nama VARCHAR(100) NOT NULL,
    username VARCHAR(50) NOT NULL,
    password VARCHAR(255) NOT NULL,
    PRIMARY KEY (id_petugas),
    UNIQUE KEY uq_petugas_username (username)
);

CREATE TABLE IF NOT EXISTS buku (
    kode_buku VARCHAR(20) NOT NULL,
    judul VARCHAR(150) NOT NULL,
    penulis VARCHAR(100) NOT NULL,
    penerbit VARCHAR(100) NOT NULL DEFAULT '-',
    tahun_terbit INT NOT NULL,
    stok INT NOT NULL DEFAULT 0,
    PRIMARY KEY (kode_buku)
);

CREATE TABLE IF NOT EXISTS log_aktivitas (
    id_log INT NOT NULL AUTO_INCREMENT,
    id_petugas VARCHAR(20) NULL,
    kode_buku VARCHAR(20) NOT NULL,
    jenis_transaksi VARCHAR(30) NOT NULL,
    waktu_transaksi DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id_log),
    CONSTRAINT fk_log_petugas
        FOREIGN KEY (id_petugas) REFERENCES petugas(id_petugas)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);

INSERT IGNORE INTO petugas (id_petugas, nama, username, password) VALUES
('PTG001', 'Admin Perpus', 'admin', 'admin123');

INSERT IGNORE INTO buku (kode_buku, judul, penulis, penerbit, tahun_terbit, stok) VALUES
('BK001', 'Dasar Pemrograman Python', 'Budi Santoso', 'Informatika', 2023, 5),
('BK002', 'Basis Data Relasional', 'Siti Aminah', 'Andi Offset', 2024, 3);