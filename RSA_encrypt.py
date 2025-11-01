# Step 1: Install pycryptodome package
# !pip install pycryptodome

# Import necessary modules from pycryptodome
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# This module converts binary data to hexadecimal
from binascii import hexlify


# Step 2: Generate new RSA key
# Create an RSA key pair with a key size of 1024 bits
key = RSA.generate(1024)

# Set the private_key variable to the generated key
private_key = key

# Derive the public key from the generated key
public_key = key.publickey()

user_data = input("Enter the data you need to encrypt: ")

# Step 3: Encrypt using public key
# Create a PKCS1_OAEP cipher object with the public key for encryption
data_to_encrypt = user_data.encode('utf-8')
cipher_rsa = PKCS1_OAEP.new(public_key)


# Encrypt the provided data using the public key
encrypted = cipher_rsa.encrypt(data_to_encrypt)

# Convert binary data to hexadecimal for display using hexlify
# print("Encrypted:", hexlify(encrypted))
print(f"Encrypted Data: {hexlify(encrypted).decode('utf-8')}")


# Step 4: Decrypt using private key
# Create a PKCS1_OAEP cipher object with the private key for decryption
cipher_rsa = PKCS1_OAEP.new(private_key)
decrypted = cipher_rsa.decrypt(encrypted)

# Display the decrypted result as a UTF-8 encoded string
print("Decrypted Data:", decrypted.decode("utf-8"))


# print(f"Encrypted (Hex): {hexlify(encrypted_message).decode('utf-8')[:60]}...")
