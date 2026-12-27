# Membership Management System

## Project Overview

Project ini merupakan final project dari Bootcamp mata kuliah Algoritma dan Pemrograman (Algopro) semester 1. Project ini dikembangkan menggunakan Python dengan tema **Membership Management System**.

Melalui project ini, saya mempelajari cara menyimpan dan mengelola data menggunakan file TXT sebagai alternatif penyimpanan selain database melalui phpMyAdmin. Data diolah menggunakan **List of Dictionaries** dalam Python, kemudian disimpan ke dalam file `members.txt` agar tetap tersedia meskipun program sudah ditutup.

## Features

- **View Member:** Menampilkan seluruh data member yang telah terdaftar, diurutkan berdasarkan total fee dari terbesar ke terkecil.
- **Insert Member:** Menambahkan data member baru yang meliputi nama member, nomor telepon, tahun lahir, jenis membership, dan duration.
- **Update Member:** Mengubah informasi member yang sudah terdaftar berdasarkan ID member atau nomor urut (Row).
- **Delete Member:** Menghapus data member dengan konfirmasi ID member.
- **Data Validation:** Memvalidasi input pengguna, terutama pada proses Insert Member, seperti nama, nomor telepon, tahun lahir, jenis membership, dan durasi.
- **Unique ID Generation:** Menghasilkan ID member menggunakan dua metode, yaitu ID berurutan (contoh: ID001, ID002) atau ID dengan angka acak, disertai pengecekan untuk menghindari duplikasi.
- **Automatic Fee Calculation:** Menghitung biaya membership berdasarkan jenis membership, durasi, dan diskon yang berlaku.

## Technologies & Concepts

- Python
- List of Dictionaries
- Functions
- Loops and Conditional Statements
- File Handling (TXT)
- Data Validation
- Random Number Generation
- Unique ID Checking
- ID Generation (Sequential and Random)
- Update Data (ID-Based and Row-Based)
- Data Sorting using `sorted()` and `lambda`
- Boolean Flags and `break` Statements

## File Structure

```text
Membership-Management-System/
│
├── main.py
├── members.txt
└── README.md
```
