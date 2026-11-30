from datetime import datetime, timedelta, timezone

import jwt
from cryptography.hazmat.primitives.asymmetric import rsa

from app.db.models import User


class JwtService:
    def __init__(self, expire_seconds: int, issuer: str, audience: str):
        #self.secret = secret
        #self.expire_minutes = expire_minutes
        self.private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        #self.key_id = str(uuid4())  # the name of this key: a new key pair gets a new name
        self.expire_seconds = expire_seconds
        self.issuer = issuer
        self.audience = audience

    def create_token(self, user: User) -> str:
        expires = datetime.now(timezone.utc) + timedelta(minutes=self.expire_seconds)
        claims = {
            "sub": str(user.id), 
            "role": user.role.value, 
            "iss": self.issuer,
            "aud": self.audience,
            #"iat": now,
            "exp": expires
        }
        return jwt.encode(claims, self.private_key, algorithm="RS256", headers = {"kid":self.key_id})

    def decode_token(self, token: str) -> dict:
        return jwt.decode(token,
            self.private_key.public_key(),
            algorithms=["RS256"],
            audience=self.audience,
            issuer=self.issuer,
            options={"require": ["exp", "sub", "iss", "aud"]}
        )

    def public_jwk(self) -> dict:
        jwk = jwt.algorithms.RSAAlgorithm.to_jwk(
            self.private_key.public_key(),
            as_dict=True
        )

        return {
            **jwk,
            "kid": self.key_id,
            "use": "sig",
            "alg": "RS256"
        }