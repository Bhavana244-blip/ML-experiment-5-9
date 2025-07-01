
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from PIL import Image

def pad(data):
    while len(data) % 16 != 0:
        data += b' '
    return data

def encrypt_image(file_path, output_path):
    with open(file_path, 'rb') as f:
        image_data = f.read()

    key = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_ECB)

    padded_data = pad(image_data)
    encrypted_data = cipher.encrypt(padded_data)

    with open(output_path, 'wb') as f:
        f.write(encrypted_data)

    print(f"\n Image encrypted and saved to {output_path}")
    print(f" Save this AES key securely:\n{key.hex()}")


encrypt_image('image.png', 'encrypted_image.enc')
