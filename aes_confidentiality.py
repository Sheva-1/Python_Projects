from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os, base64

key = AESGCM.generate_key(bit_length=256)
aes = AESGCM(key)
nonce = os.urandom(12)
ct = aes.encrypt(nonce, b"TopSecret", None)
print("Encrypted:", base64.b64encode(nonce + ct).decode())