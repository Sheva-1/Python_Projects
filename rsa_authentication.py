from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
import base64

priv = rsa.generate_private_key(public_exponent=65537, key_size=2048)
signature = priv.sign(b"AuthenticateMe",
    padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
    hashes.SHA256())
print("Signature:", base64.b64encode(signature).decode())