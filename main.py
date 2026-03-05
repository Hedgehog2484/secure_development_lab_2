import hashlib
import time

from cracker import loop
from hash_functions import hash_argon2, create_bcrypt_hasher


if __name__ == "__main__":
    print("Какой тип хэша используем?")
    print("(1) - SHA1")
    print("(2) - MD5")
    print("(3) - bcrypt")
    print("(4) - argon2")

    htype = input("Опция: ").strip()

    print("Введите хэш: ")
    inp_hash = input("Хэш: ")
    res = None
    
    # Запускаем таймер
    start_time = time.time()

    match htype:
        case "1":
            print("[Используем SHA1]")
            res = loop(hashlib.sha1, inp_hash)
        case "2":
            print("[Используем MD5]")
            res = loop(hashlib.md5, inp_hash)
        case "3":
            print("[Используем bcrypt]")
            bcrypt_hasher = create_bcrypt_hasher(inp_hash)
            res = loop(bcrypt_hasher, inp_hash)
        case "4":
            print("[Используем argon2]")
            res = loop(hash_argon2, inp_hash)
        case _:
            raise Exception("Введён невалидный тип хэша")
    
    # Останавливаем таймер
    elapsed_time = time.time() - start_time
    
    if res == None:
        print("Не получилось подобрать пароль")
    else:
        print(f"Пароль: {res}")
    
    print(f"Затраченное время: {elapsed_time:.2f} секунд")
