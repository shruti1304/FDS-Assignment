import socket
import json

from crypto_utils import sign_message
from keys import load_or_create_keys

private_key, public_key = load_or_create_keys(0)

payload = {
    "type": "TRANSACTION",
    "data": {
        "id": 1,
        "amount": 100
    }
}

signature = sign_message(
    private_key,
    json.dumps(payload).encode()
)

packet = {
    "payload": payload,
    "signature": signature.hex(),
    "sender": 0
}

s = socket.socket()

s.connect(("node5", 6005))

s.send(
    json.dumps(packet).encode()
)

s.close()