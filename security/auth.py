import os
import secrets

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials

security = HTTPBasic()


def verify_credentials(
    credentials: HTTPBasicCredentials = Depends(security)
):
    username = os.getenv("DEMO_USERNAME")
    password = os.getenv("DEMO_PASSWORD")

    if not username or not password:
        raise HTTPException(
            status_code=503,
            detail="Authentication not configured"
        )

    valid_username = secrets.compare_digest(
        credentials.username.encode(),
        username.encode()
    )

    valid_password = secrets.compare_digest(
        credentials.password.encode(),
        password.encode()
    )

    if not (valid_username and valid_password):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"}
        )

    return credentials.username