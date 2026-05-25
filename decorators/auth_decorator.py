from functools import wraps
from fastapi import HTTPException


def require_auth(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        token=kwargs.get("token")

        if token!="secret123":

            raise HTTPException(
                status_code=401,
                detail="Unauthorized"
            )

        return func(*args, **kwargs)

    return wrapper