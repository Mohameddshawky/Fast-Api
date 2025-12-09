from passlib.context import CryptContext

pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated="auto")


class hash():
    def bcrypt(password: str):
            hashed_password = pwd_cxt.hash(password)
            return hashed_password