input_string = input("Enter a string: ")
xor_key = 42
encrypted = ''.join(chr(ord(char) ^ xor_key) for char in input_string)
decrypted = ''.join(chr(ord(char) ^ xor_key) for char in encrypted)

print("Original string:", input_string)
print("Encrypted text:", repr(encrypted))
print("Decrypted text:", decrypted)
