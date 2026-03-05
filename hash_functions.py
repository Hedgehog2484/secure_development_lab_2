import bcrypt
import argon2.low_level


def hash_argon2(data):
    password = data.decode("utf-8")
    salt = bytes("saltsalt", "utf-8")
    
    hash_value = argon2.low_level.hash_secret(
        secret=password.encode("utf-8"),
        salt=salt,
        time_cost=3,
        memory_cost=65536,
        parallelism=2,
        hash_len=32,
        type=argon2.low_level.Type.ID
    )
    
    return hash_value.decode("utf-8")


def extract_bcrypt_salt(hash_value):
    parts = hash_value.split('$')
    if len(parts) >= 4:
        salt_part = parts[3][:22]
        return f"${parts[1]}${parts[2]}${salt_part}"
    return None


def create_bcrypt_hasher(hash_value):
    salt = extract_bcrypt_salt(hash_value)
    if salt is None:
        raise ValueError("Неверный формат bcrypt хэша")
    
    def hasher(data):
        password = data.decode("utf-8")
        return bcrypt.hashpw(password.encode("utf-8"), salt.encode("utf-8")).decode("utf-8")
    
    return hasher