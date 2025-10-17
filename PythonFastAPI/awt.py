from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel

# app = FastAPI()

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Fake user DB (key should match the username used in the form)
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer

# Setup
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Fake user DB
# fake_user_db = {
#     "demouser": {
#         "username": "demouser",
#         # Hashed version of "demouser" using bcrypt
#         "hashed_password":"$2b$12$l0d.A5kui0GmeDkLHm5E6e7Dalh0i/7v39MfKXjCETan/nFvLIGo6",
#     }
# }
colors=["red","green","blue"]
fake_user_db = {
    "admin": {
        "username": "admin",
        "hashed_password": pwd_context.hash("adminpass"),
        "role": "admin"

    },
    "user1": {
        "username": "user1",
        "hashed_password": pwd_context.hash("user1pass"),
        "role": "user"

    },
    "user2": {
        "username": "user2",
        "hashed_password": pwd_context.hash("user2pass"),
        "role": "user"
    },
}

class ColorInput(BaseModel):
    color: str

# -------- Authentication Helpers -------- #

def hash_password(plain_password: str) -> str:
    """
    Hashes a plain password, ensuring it's max 72 bytes for bcrypt compatibility.
    """
    return pwd_context.hash(plain_password[:72])

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies a plain password against the hashed password.
    """
    # breakpoint()

    return pwd_context.verify(plain_password, hashed_password)


def authenticate_user(username: str, password: str):
    user = fake_user_db.get(username)
    if not user or not verify_password(password, user["hashed_password"]):
        return None
    return user

def create_access_token(data: dict, expires_delta: timedelta = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid authentication credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        role: str = payload.get("role")
        if username is None or role is None:
            raise credentials_exception
        user = fake_user_db.get(username)
        if user is None:
            raise credentials_exception
        user["role"] = role
        return user
    except JWTError:
        raise credentials_exception