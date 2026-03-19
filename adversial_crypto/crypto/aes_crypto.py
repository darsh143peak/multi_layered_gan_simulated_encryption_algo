from Crypto.Cipher import AES
import base64
import hashlib


class AESCrypto:

    def __init__(self, key):

        if isinstance(key, str):
            key = hashlib.sha256(key.encode()).digest()

        self.key = key[:16]


    def encrypt(self, text):

        cipher = AES.new(self.key, AES.MODE_EAX)

        ciphertext, tag = cipher.encrypt_and_digest(text.encode())

        data = cipher.nonce + tag + ciphertext

        return base64.b64encode(data).decode()


    def decrypt(self, enc):

        data = base64.b64decode(enc)

        nonce = data[:16]
        tag = data[16:32]
        ciphertext = data[32:]

        cipher = AES.new(self.key, AES.MODE_EAX, nonce=nonce)

        text = cipher.decrypt_and_verify(ciphertext, tag)

        return text.decode()