from Crypto.Cipher import AES
from PIL import Image
import base64

def unpad(data):
    return data.rstrip(b' ')

def decrypt_image(encrypted_path, output_path, key_hex):
    with open(encrypted_path, 'rb') as f:
        encrypted_data = f.read()

    key = bytes.fromhex(key_hex)
    cipher = AES.new(key, AES.MODE_ECB)

    decrypted_data = unpad(cipher.decrypt(encrypted_data))

    with open(output_path, 'wb') as f:
        f.write(decrypted_data)

    print(f"\n💌 Image decrypted and saved to {output_path}")

# Example usage
decrypt_image('encrypted_image.enc', 'decrypted_image.png', '3083d2dd371b65f1eb93c192293bfd59')
