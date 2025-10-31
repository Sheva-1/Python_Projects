import hmac, hashlib, base64
msg = b"DataIntegrity"
key = b"superkey"
digest = hmac.new(key, msg, hashlib.sha256).digest()
print("HMAC:", base64.b64encode(digest).decode())