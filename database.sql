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

INSERT IGNORE INTO petugas (id_petugas, nama, username, password) VALUES
('PTG001', 'Admin Perpus', 'admin', 'admin123');