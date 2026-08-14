import bcrypt

def hash_password(password: str):
    return bcrypt.hashpw(password=password.encode("utf-8"), salt=bcrypt.gensalt(rounds=12)).decode("utf-8")

def verify_password(password:str, hash_password: str):
    return bcrypt.checkpw(password.encode("utf-8"), hashed_password=hash_password.encode("utf-8"))


if __name__ == "__main__":
    password = "Rikkei@123"
    hashed_password = hash_password(password)
    print(hashed_password)
    print(verify_password("Rikkei@123", hashed_password))
    print(verify_password("Rikkei@456", hashed_password))
    
