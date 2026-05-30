from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes
from pathlib import Path

MAGIC = b"AESFILE1"
SALT_SIZE = 16
ITERATIONS = 200000


def buat_key(password, salt):
    """
    Mengubah password menjadi key AES 256-bit.
    Password tidak langsung digunakan sebagai key.
    """
    key = PBKDF2(
        password.encode("utf-8"),
        salt,
        dkLen=32,
        count=ITERATIONS,
        hmac_hash_module=SHA256
    )
    return key


def encrypt_file(nama_file, password):
    path = Path(nama_file)

    if not path.exists():
        print("File tidak ditemukan.")
        return

    if path.suffix.lower() != ".pdf":
        print("Program ini hanya menerima file PDF.")
        return

    data = path.read_bytes()

    salt = get_random_bytes(SALT_SIZE)
    key = buat_key(password, salt)

    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(data)

    output_file = path.with_suffix(path.suffix + ".enc")

    with open(output_file, "wb") as file:
        file.write(MAGIC)
        file.write(salt)
        file.write(cipher.nonce)
        file.write(tag)
        file.write(ciphertext)

    print("\n=== HASIL ENKRIPSI ===")
    print("File sebelum enkripsi :", path.name)
    print("File setelah enkripsi :", output_file.name)
    print("Status                : File berhasil dienkripsi")


def decrypt_file(nama_file, password):
    path = Path(nama_file)

    if not path.exists():
        print("File tidak ditemukan.")
        return

    data = path.read_bytes()

    if data[:8] != MAGIC:
        print("File ini bukan file hasil enkripsi program ini.")
        return

    salt = data[8:24]
    nonce = data[24:40]
    tag = data[40:56]
    ciphertext = data[56:]

    key = buat_key(password, salt)

    try:
        cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)

        nama_asli = path.name.replace(".enc", "")
        output_file = path.with_name("decrypted_" + nama_asli)

        with open(output_file, "wb") as file:
            file.write(plaintext)

        print("\n=== HASIL DEKRIPSI ===")
        print("File terenkripsi      :", path.name)
        print("File hasil dekripsi   :", output_file.name)
        print("Status                : File berhasil didekripsi")

    except ValueError:
        print("\nDekripsi gagal.")
        print("Password salah atau file telah berubah/rusak.")


def menu():
    while True:
        print("\n=== APLIKASI ENKRIPSI FILE PDF MENGGUNAKAN AES ===")
        print("1. Encrypt file PDF")
        print("2. Decrypt file PDF")
        print("3. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            nama_file = input("Masukkan nama/path file PDF: ")
            password = input("Masukkan password/key: ")
            encrypt_file(nama_file, password)

        elif pilihan == "2":
            nama_file = input("Masukkan nama/path file .enc: ")
            password = input("Masukkan password/key: ")
            decrypt_file(nama_file, password)

        elif pilihan == "3":
            print("Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")


menu() 