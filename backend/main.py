# Note: 
# Private key stays only on backend 
# public key can be shared with frontend
# this is RSA asymmetric encryption example

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from jose import jwt

import json 
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


app = FastAPI()

#

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins for now
    allow_credentials=True,
    allow_methods=["*"],  # allow GET, POST, OPTIONS etc
    allow_headers=["*"],  # allow all headers
)
app.mount("/ui", StaticFiles(directory="../frontend", html=True), name="frontend")


class EncodeRequest(BaseModel):
    payload: str
    # payload: dict


class VerifyRequest(BaseModel):
    token: str
    public_key: str

class DecodeRequest(BaseModel):
    token: str
    


# Load keys
with open("private.pem", "r") as f:
    PRIVATE_KEY = f.read()

with open("public.pem", "r") as f:
    PUBLIC_KEY = f.read()

ALGORITHM = "RS256"


@app.post("/encode")
def encode(data: EncodeRequest):
    try:
        payload_dict = json.loads(data.payload)  # data.payload is a string
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid JSON payload")

    token = jwt.encode(payload_dict, PRIVATE_KEY, algorithm=ALGORITHM)
    return {"token": token}


@app.post("/decode")
# def decode(token_data: dict):
#     try:
#         decoded = jwt.decode(
#             token_data["to.ken"],
#             PUBLIC_KEY,
#             algorithms=[ALGORITHM]

    #     )
    #     return decoded
    # except Exception:
    #     raise HTTPException(status_code=401, detail="Invalid token")




@app.post("/decode")
def decode(data: DecodeRequest):
    try:
        decoded = jwt.decode(
            data.token,
            PUBLIC_KEY,
            algorithms=[ALGORITHM]
        )
        return decoded
    except Exception as e:
        raise HTTPException(status_code=401, detail=str(e))

@app.post("/verify")
def verify(data: VerifyRequest):
    try:
        jwt.decode(
            data.token,
            data.public_key,
            algorithms=["RS256"]
        )
        return {
            "valid": True,
            "message": "JWT signature is valid. Token not modified."
        }
    except Exception as e:
        return {
            "valid": False,
            "message": "Invalid or modified token"
        }
