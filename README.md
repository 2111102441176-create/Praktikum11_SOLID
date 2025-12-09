# Refactoring Sistem Validasi Registrasi Mahasiswa Menggunakan Prinsip SOLID (SRP, OCP, DIP)

## Deskripsi
Project ini berisi implementasi refactoring dari sistem validasi registrasi mahasiswa. Kode awal menggabungkan seluruh aturan validasi dalam satu class sehingga melanggar prinsip SOLID. Versi setelah refactoring telah menerapkan SRP, OCP, dan DIP.

## Struktur Folder
- before_refactoring/ → kode sebelum refactoring
- after_refactoring/ → kode setelah refactoring (SOLID)
- rules/ → kumpulan validation rule
- main.py → file eksekusi utama

## Pelanggaran SOLID pada Kode Awal
- **SRP**: Satu class menangani banyak aturan validasi
- **OCP**: Penambahan rule baru harus mengubah class lama
- **DIP**: Bergantung pada implementasi konkret (if/else)

## Perbaikan Setelah Refactoring
- Rule dipisah menjadi class berbeda (SRP)
- Rule baru dapat ditambahkan tanpa mengubah kode lama (OCP)
- RegistrationService hanya bergantung pada interface IValidationRule (DIP)

## Challenge OCP
Rule baru `JadwalBentrokRule` ditambahkan tanpa modifikasi kode lama.

## ▶Cara Menjalankan
```
cd after_refactoring
python main.py
```

## Identitas
Nama: Della Astriyani
