import os, hashlib, base64
salt = os.urandom(16)
dk = hashlib.pbkdf2_hmac('sha256', b'StrongPassword', salt, 100000)
print("Hash:", base64.b64encode(dk).decode())