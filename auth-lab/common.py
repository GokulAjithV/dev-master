"""
shared fake user DB + Password helpers shared by all labs

Users:
    gokul / gokul123 -> admin
    sundhar / sundhar123 -> user
"""
import bcrypt

BCRYPT_ROUNDS = 10

def hash_password(password: str) -> bytes:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt(rounds=BCRYPT_ROUNDS))

def verify_password(password: str, password_hash: bytes) -> bool:
    return bcrypt.checkpw(password.encode(), password_hash)

USERS: dict[str, dict] = {
    "gokul": {
        "id": 1, 
        "username": "gokul",
        "role": "admin",
        "password_hash": hash_password("gokul123")
    },
    "sundhar": {
        "id": 2, 
        "username": "sundhar",
        "role": "user",
        "password_hash": hash_password("sundhar123")
    },
}

_DUMMY_HASH = hash_password("dummary-password-for-timing")

def authenticate(username: str, password: str) -> dict | None:
    user = USERS.get(username)
    if user is None:
        verify_password(password, _DUMMY_HASH)
        return None
    if not verify_password(password, user["password_hash"]):
        print("Invalid Password")
        return None
    return user
