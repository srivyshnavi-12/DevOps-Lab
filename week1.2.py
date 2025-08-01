input_string = input("Enter a string: ")
bit_val = 127
and_res = ''.join(chr(ord(char) & bit_val) for char in input_string)
xor_res = ''.join(chr(ord(char) ^ bit_val) for char in input_string)
xor_dec = ''.join(chr(ord(c) ^ bit_val) for c in xor_res)

print("Original text:", input_string)
print("AND result:", repr(and_res))
print("XOR encrypted:", repr(xor_res))
print("Decrypted:", xor_dec)
