import os
import tarfile
from Crypto.Cipher import AES

def symmetric_decrypt(encrypted_data, key):
    iv = encrypted_data[:16]
    cipher = AES.new(key, AES.MODE_CFB, iv, segment_size=128)
    return cipher.decrypt(encrypted_data[16:])

def decrypt_files():
    try:
        with open("key.bin", "rb") as key_file:
            symmetric_key = key_file.read()
    except FileNotFoundError:
        print("Error: key.bin not found!")
        return
    
    files_to_decrypt = ["system_info.txt.enc", "keylogger.txt.enc", "keylogger_letters.txt.enc", "clipboard.txt.enc"]
    
    for file in files_to_decrypt:
        try:
            with open(file, "rb") as f:
                encrypted_data = f.read()
            data = symmetric_decrypt(encrypted_data, symmetric_key)
            with open(file[:-4], "wb") as f:
                f.write(data)
            os.remove(file)
        except FileNotFoundError:
            continue

def decrypt_screenshots_folder():
    try:
        with open("key.bin", "rb") as key_file:
            symmetric_key = key_file.read()
    except FileNotFoundError:
        print("Error: key.bin not found!")
        return
    
    tar_file = "screenshots.tar.gz.enc"
    
    with open(tar_file, "rb") as f:
        encrypted_data = f.read()
    
    data = symmetric_decrypt(encrypted_data, symmetric_key)
    
    with open("screenshots.tar.gz", "wb") as f:
        f.write(data)
    
    with tarfile.open("screenshots.tar.gz", "r:gz") as tar:
        tar.extractall()
    
    os.remove("screenshots.tar.gz")

decrypt_files()
decrypt_screenshots_folder()
