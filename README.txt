pip install "fastapi[standard]" "sqlalchemy[asyncio]" asyncmy cryptography alembic pydantic-settings "pwdlib[argon2]" pyjwt

pwdlib[argon2]	Secure password hashing and verification
pyjwt	Generate and verify JWT tokens

-------

The Password Ladder

1. Plain text password  -> Not a good way 
2. Encryption ->    
    Encryption is reversible 
    Encrypted = Encrypt(Password, key)

    And when we need the original password back
    Password = Decrypt(Encrypted, key)

3. Hashing 
    It is not reversible 
    A hash function takes an input and produces a fixed-length output.
    Hash = SHA1(Password)
    Unlike encryption, hashing is designed to be one-way.

4. Salt + Hashing
    A salt is a randomly generated value added to a password before hashing.
    Hash = SHA1(Password + Salt)

5. Argon2 -> Slow password hashing


------------

HTTP is a stateless protocol

Two ways to remember a user : 

1. Session 
    -> 
2. Token
    JWT -> JSON Web Token
    Structure of JWT -> Header.Payload.Signature
    Header -> tells us about how the token is signed
    Payload -> Contains the info about the user
        sub -> whot the token belongs to 
        exp -> Expiration time
        role -> User's role
    Signature -> 
        Protects the integrity of the token