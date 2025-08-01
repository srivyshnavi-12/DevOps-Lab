def encrypt(text, shift):
    encrypted_text = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted_char = chr((ord(char) - base + shift) % 26 + base)
            encrypted_text += shifted_char
        else:
            encrypted_text += char 

    return encrypted_text


def decrypt(text, shift):
    decrypted_text = ""

    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted_char = chr((ord(char) - base - shift) % 26 + base)
            decrypted_text += shifted_char
        else:
            decrypted_text += char

    return decrypted_text

if __name__ == "__main__":
    msg1 = "Hello, Caesar Cipher!"
    shift1 = 3

    encrypted1 = encrypt(msg1, shift1)
    decrypted1 = decrypt(encrypted1, shift1)

    print("=== Example 1 ===")
    print("Original :", msg1)
    print("Encrypted:", encrypted1)
    print("Decrypted:", decrypted1)
    print()


    msg2 = "Python is Fun! 123"
    shift2 = 5

    encrypted2 = encrypt(msg2, shift2)
    decrypted2 = decrypt(encrypted2, shift2)

    print("=== Example 2 ===")
    print("Original :", msg2)
    print("Encrypted:", encrypted2)
    print("Decrypted:", decrypted2)
