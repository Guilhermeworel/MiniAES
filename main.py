from aes import SimplifiedAES

if __name__ == "__main__":
    key = 0b0100101011110101
    plaintext = 0b1101011100101000

    aes = SimplifiedAES(key)

    ciphertext = aes.encrypt(plaintext)
    print("Ciphertext:", bin(ciphertext))

    decrypted = aes.decrypt(ciphertext)
    print("Decrypted:", bin(decrypted))