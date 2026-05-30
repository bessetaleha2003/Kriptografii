# Aplikasi Enkripsi File PDF Menggunakan AES

## Deskripsi Program

Program ini merupakan aplikasi sederhana untuk melakukan enkripsi dan dekripsi file PDF menggunakan algoritma AES. Program dibuat menggunakan bahasa pemrograman Python dan library `pycryptodome`.

File PDF asli akan dienkripsi menjadi file baru dengan ekstensi `.enc`. File terenkripsi tersebut tidak dapat dibuka seperti PDF biasa. Untuk mengembalikan file ke bentuk semula, pengguna harus melakukan proses dekripsi menggunakan password/key yang sama dengan saat proses enkripsi.

## Materi

Materi yang digunakan dalam program ini adalah:

* DES dan AES
* Implementasi AES menggunakan Python
* Enkripsi dan dekripsi file
* Penggunaan password/key
* Mode AES EAX

## Library yang Digunakan

Program ini menggunakan library:

```bash
pycryptodome
```

Install library dengan perintah:

```bash
pip install pycryptodome
```

## Struktur File

```text
Tugas_AES
│
├── aes_pdf.py
└── contoh_file.pdf
```

Setelah program dijalankan, struktur file dapat menjadi:

```text
Tugas_AES
│
├── aes_pdf.py
├── contoh_file.pdf
├── contoh_file.pdf.enc
└── decrypted_contoh_file.pdf
```

## Penjelasan File

| Nama File                   | Keterangan                     |
| --------------------------- | ------------------------------ |
| `aes_pdf.py`                | Source code utama program      |
| `contoh_file.pdf`           | File PDF asli sebelum enkripsi |
| `contoh_file.pdf.enc`       | File hasil enkripsi            |
| `decrypted_contoh_file.pdf` | File hasil dekripsi            |

## Cara Menjalankan Program

1. Pastikan Python sudah terinstall di laptop atau komputer.
2. Simpan file `aes_pdf.py` dan `contoh_file.pdf` dalam satu folder yang sama.
3. Contoh struktur folder:

```text
Tugas_AES
│
├── aes_pdf.py
└── contoh_file.pdf
```

4. Buka folder `Tugas_AES`.
5. Klik kanan pada area kosong di dalam folder, lalu pilih **Open in Terminal** atau **Open PowerShell here**.
6. Install library `pycryptodome` dengan perintah:

```bash
pip install pycryptodome
```

7. Jalankan program dengan perintah:

```bash
python aes_pdf.py
```

Jika menggunakan perintah `py`, jalankan:

```bash
py aes_pdf.py
```

8. Setelah program berjalan, akan muncul menu:

```text
=== APLIKASI ENKRIPSI FILE PDF MENGGUNAKAN AES ===
1. Encrypt file PDF
2. Decrypt file PDF
3. Keluar
```

## Cara Enkripsi File

Untuk melakukan enkripsi file PDF, pilih menu:

```text
1
```

Kemudian masukkan nama file PDF:

```text
contoh_file.pdf
```

Lalu masukkan password/key, misalnya:

```text
leha321
```

Jika enkripsi berhasil, program akan menampilkan:

```text
=== HASIL ENKRIPSI ===
File sebelum enkripsi : contoh_file.pdf
File setelah enkripsi : contoh_file.pdf.enc
Status                : File berhasil dienkripsi
```

Setelah itu, di dalam folder akan muncul file baru:

```text
contoh_file.pdf.enc
```

File tersebut adalah file PDF yang sudah terenkripsi.

## Cara Dekripsi File

Untuk melakukan dekripsi file, pilih menu:

```text
2
```

Kemudian masukkan nama file hasil enkripsi:

```text
contoh_file.pdf.enc
```

Masukkan password/key yang sama seperti saat proses enkripsi:

```text
leha321
```

Jika dekripsi berhasil, program akan menampilkan:

```text
=== HASIL DEKRIPSI ===
File terenkripsi      : contoh_file.pdf.enc
File hasil dekripsi   : decrypted_contoh_file.pdf
Status                : File berhasil didekripsi
```

Setelah itu, di dalam folder akan muncul file baru:

```text
decrypted_contoh_file.pdf
```

File tersebut adalah file hasil dekripsi yang sudah kembali menjadi file PDF.

## Cara Kerja Program

Program membaca file PDF dalam bentuk byte. Setelah itu, password yang dimasukkan oleh pengguna diproses menggunakan PBKDF2 untuk menghasilkan key AES 256-bit. Key tersebut digunakan dalam proses enkripsi menggunakan AES mode EAX.

Pada proses enkripsi, file asli diubah menjadi ciphertext atau data terenkripsi. Program juga menyimpan salt, nonce, dan tag ke dalam file hasil enkripsi. Salt digunakan dalam proses pembentukan key, nonce digunakan dalam mode AES EAX, sedangkan tag digunakan untuk memverifikasi keaslian data saat proses dekripsi.

Pada proses dekripsi, pengguna harus memasukkan password/key yang sama. Jika password benar dan file tidak rusak, maka file terenkripsi dapat dikembalikan ke bentuk PDF semula. Jika password salah atau file berubah, maka proses dekripsi akan gagal.

## Mode AES yang Digunakan

Mode AES yang digunakan dalam program ini adalah AES EAX. Mode EAX digunakan karena dapat melakukan enkripsi sekaligus autentikasi data. Dengan mode ini, program tidak hanya mengamankan isi file, tetapi juga dapat mendeteksi jika file terenkripsi mengalami perubahan atau kerusakan.

## Analisis DES dan AES

DES atau Data Encryption Standard adalah algoritma enkripsi simetris lama yang menggunakan ukuran key 56 bit. Karena ukuran key DES tergolong pendek, DES saat ini sudah dianggap kurang aman dan rentan terhadap serangan brute force.

AES atau Advanced Encryption Standard adalah algoritma enkripsi simetris yang lebih modern dan lebih aman dibandingkan DES. AES memiliki pilihan panjang key 128 bit, 192 bit, dan 256 bit. Pada program ini digunakan AES-256 karena key yang dihasilkan memiliki panjang 32 byte atau 256 bit.

AES lebih banyak digunakan pada sistem keamanan modern karena lebih kuat, efisien, dan sulit dibobol dibandingkan DES.

## Kesimpulan

Program ini berhasil menerapkan algoritma AES untuk melakukan enkripsi dan dekripsi file PDF. File asli `contoh_file.pdf` dapat dienkripsi menjadi `contoh_file.pdf.enc`, kemudian dapat dikembalikan lagi menjadi `decrypted_contoh_file.pdf` menggunakan password/key yang sama. Dengan menggunakan AES mode EAX, file menjadi lebih aman karena isi file terenkripsi dan dapat diverifikasi keasliannya saat proses dekripsi.
