from cryptography.fernet import Fernet

KEY = Fernet.generate_key()
fernet = Fernet(KEY)

def encrypt_log(data):
    return fernet.encrypt(data.encode()).decode()

def decrypt_log(data):
    return fernet.decrypt(data.encode()).decode()
