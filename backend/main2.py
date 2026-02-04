from fastapi import FastAPI
from pydantic import BaseModel
from jose import jwt

from fastapi import HTTPException


app = FastAPI()

class EncodeRequest(BaseModel):
    payload: str

SECRET_KEY = "my-secret-key"  #JWT signature is private, payload is public
ALGORITHM = "HS256"

# This is encoding
@app.post("/encode")
def encode(data: EncodeRequest):
    token = jwt.encode(
        {"payload": data.payload},
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return {"token": token}

# This is decoding
@app.post("/decode")
def decode(token_data: dict):
    try:
        decoded = jwt.decode(
            token_data["token"],
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return decoded
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
