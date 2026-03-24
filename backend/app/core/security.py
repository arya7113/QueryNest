from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer
from app.core.config import settings

security = HTTPBearer()

def create_access_token(data: dict):
    data["exp"] = datetime.utcnow() + timedelta(minutes=60)
    return jwt.encode(data, settings.JWT_SECRET_KEY, algorithm="HS256")


def get_current_user(token=Depends(security)):
    try:
        payload = jwt.decode(
            token.credentials,
            settings.JWT_SECRET_KEY,
            algorithms=["HS256"]
        )
        return payload
    except:
        raise HTTPException(status_code=401, detail="Invalid token")