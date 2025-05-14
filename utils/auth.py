from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime, timezone, timedelta
from jose import jwt, JWTError
from pydantic import ValidationError

from utils.settings import get_settings
from schemas.token import TokenPayload
from configs.mongo import MongoClient


oauth = OAuth2PasswordBearer(tokenUrl="/auth/login", scheme_name="JWT")


def create_access_token(subject: str, expires_delta: int = None) -> str:
    key = get_settings().jwt_secret
    if expires_delta is not None:
        expires = datetime.now(timezone.utc) + timedelta(minutes=expires_delta)
    else:
        expires = datetime.now(timezone.utc) + timedelta(minutes=45)

    encode = {"expire": int(expires.timestamp()), "subject": subject}

    return jwt.encode(encode, key)


async def auth_user(token: str = Depends(oauth)) -> bool:
    key = get_settings().jwt_secret
    try:
        payload = jwt.decode(token, key)
        token_data = TokenPayload(**payload)
        if datetime.fromtimestamp(token_data.expire, timezone.utc) < datetime.now(
            timezone.utc
        ):
            raise HTTPException(
                status_code=401,
                detail="Token expired",
                headers={"WWW-Authenticate": "Bearer"},
            )

        users_collection = MongoClient().get_collection("users")
        if not await users_collection.find_one({"email": token_data.subject}):
            raise HTTPException(
                status_code=404,
                detail="User not found",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return True
    except (JWTError, ValidationError) as e:
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        ) from e
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while authenticating: {e}",
        ) from e


async def verify_token(token: str) -> str:
    key = get_settings().jwt_secret
    try:
        payload = jwt.decode(token, key)
        token_data = TokenPayload(**payload)
        if datetime.fromtimestamp(token_data.expire, timezone.utc) < datetime.now(
            timezone.utc
        ):
            raise HTTPException(
                status_code=401,
                detail="Token expired",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return "Valid"
    except (JWTError, ValidationError) as e:
        raise HTTPException(
            status_code=401,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        ) from e
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while verifying token: {e}",
        ) from e
