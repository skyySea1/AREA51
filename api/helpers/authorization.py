from pwdlib import PasswordHash, exceptions


pwd = PasswordHash.recommended()


def hash_password(password: str) -> str:
    try:
        return pwd.hash(password)
    except exceptions.PwdlibError as e:
        raise Exception(f"Error hashing password: {e.message}")


def verify_password(password: str, hashed_password: str) -> bool:
    try:
        return pwd.verify(password, hashed_password)
    except exceptions.PwdlibError as e:
        raise Exception(f"Error verifying password: {e.message}")


