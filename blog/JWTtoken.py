from datetime import datetime,timedelta
from jose import jwt,JWTError
secret_key="Z9z3q5T02oxCcTr02jju9Z5y9tdaejY136WIZjjNG14pRYjanLWsDTQS4Dhwbtwa"
algorithm="HS256"
access_token_expire_minutes=30




def create_access_token(data:dict):
    to_encode=data.copy()

    expire=datetime.utcnow()+timedelta(minutes=access_token_expire_minutes)

    to_encode.update({"exp":expire})
    encoded_jwt=jwt.encode(to_encode,secret_key,algorithm=algorithm)
    return encoded_jwt


