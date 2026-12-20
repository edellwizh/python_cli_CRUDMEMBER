# Membership Management System

## Project Overview

Project ini merupakan final project dari Bootcamp mata kuliah Algoritma dan Pemrograman (Algopro) semester 1. Project ini dikembangkan menggunakan Python dengan tema Membership Management System.

Melalui project ini, saya mempelajari cara menyimpan dan mengelola data menggunakan file TXT sebagai alternatif penyimpanan selain database melalui phpMyAdmin. Data diolah menggunakan List of Dictionaries dalam Python, kemudian disimpan ke dalam file `members.txt` agar tetap tersedia meskipun program sudah ditutup.

## Fitur Program

- **View Member:** Menampilkan seluruh data member yang telah terdaftar, dengan pengurutan berdasarkan total fee dari terbesar ke terkecil.
- **Insert Member:** Menambahkan data member baru beserta informasi membership.
- **Update Member:** Mengubah informasi member yang sudah terdaftar.
- **Delete Member:** Menghapus data member dengan konfirmasi.
- **Data Validation:** Memvalidasi input pengguna, seperti nama, nomor telepon, tahun lahir, jenis membership, dan durasi.
- **Unique ID Generation:** Menghasilkan ID member secara acak dan memeriksa apakah ID tersebut sudah digunakan untuk menghindari duplikasi.
- **Automatic Fee Calculation:** Menghitung biaya membership berdasarkan jenis membership, durasi, dan diskon yang berlaku.

## Teknologi dan Konsep yang Digunakan

- Python
- List of Dictionaries
- Functions
- Loops dan Conditional Statements
- File Handling (TXT)
- Data Validation
- Random Number Generation
- Unique ID Checking
- Sorting Data menggunakan `sorted()` dan `lambda`
- Boolean Flag dan `break` untuk pemeriksaan ID unik

## File Structure

- `main.py`: Berisi logika program dan pengelolaan data member.
- `members.txt`: Digunakan untuk menyimpan data member secara permanen.
