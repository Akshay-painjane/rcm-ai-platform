from fastapi import APIRouter
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend
import base64
import json

from app.core.config import settings

router = APIRouter(tags=["Keys"])

def _base64url_uint(val: int) -> str:
    bys = val.to_bytes((val.bit_length() + 7) // 8, "big")
    return base64.urlsafe_b64encode(bys).rstrip(b"=").decode("utf-8")


@router.get("/.well-known/jwks.json")
def jwks():
    public_key = serialization.load_pem_public_key(
        settings.JWT_PUBLIC_KEY.encode(),
        backend=default_backend(),
    )

    numbers = public_key.public_numbers()

    return {
        "keys": [
            {
                "kty": "RSA",
                "kid": "auth-service-key",
                "use": "sig",
                "alg": "RS256",
                "n": _base64url_uint(numbers.n),
                "e": _base64url_uint(numbers.e),
            }
        ]
    }
