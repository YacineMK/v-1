import secrets

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from utils.settings import config


def require_api_key(credentials: HTTPAuthorizationCredentials = Depends(HTTPBearer())) -> None:
    # shortcut: one key for everyone, add users and channel owners before opening this to the public.
    if not secrets.compare_digest(credentials.credentials.encode(), config.API_KEY.encode()):
        raise HTTPException(status_code=401, detail="Invalid API key")
