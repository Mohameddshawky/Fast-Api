
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")
from fastapi import HTTPException,status
from jose import JWTError,jwt
from blog import schemas
from blog.JWTtoken import secret_key,algorithm




def get_current_user(token: str =Depends(oauth2_scheme)):
    credentials_exception=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credentials",
        headers={"WWW-Authenticate":"Bearer"},
    )
    try:
        payload=jwt.decode(token,secret_key,algorithms=[algorithm])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        token_data=schemas.TokenData(username=email)
    except JWTError:
        raise credentials_exception