def generate_key_square(keyword):
    keyword = keyword.upper().replace("J", "I")
    seen = set()
    key_square = []

    for char in keyword:
        if char.isalpha() and char not in seen:
            seen.add(char)
            key_square.append(char)

    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if char not in seen:
            seen.add(char)
            key_square.append(char)

    return [key_square[i:i + 5] for i in range(0, 25, 5)]


def prepare_plaintext(text):
    text = text.upper().replace("J", "I")
    cleaned = ''.join([char for char in text if char.isalpha()])

    digraphs = []
    i = 0
    while i < len(cleaned):
        a = cleaned[i]
        b = ''
        if i + 1 < len(cleaned):
            b = cleaned[i + 1]
            if a == b:
                b = 'X'
                i += 1
            else:
                i += 2
        else:
            b = 'X'
            i += 1
        digraphs.append(a + b)
    return digraphs


def find_position(square, letter):
    for row in range(5):
        for col in range(5):
            if square[row][col] == letter:
                return row, col
    return None


def encrypt_pair(pair, square):
    a, b = pair[0], pair[1]
    row1, col1 = find_position(square, a)
    row2, col2 = find_position(square, b)

    if row1 == row2:
        return square[row1][(col1 + 1) % 5] + square[row2][(col2 + 1) % 5]
    elif col1 == col2:
        return square[(row1 + 1) % 5][col1] + square[(row2 + 1) % 5][col2]
    else:
        return square[row1][col2] + square[row2][col1]


def decrypt_pair(pair, square):
    a, b = pair[0], pair[1]
    row1, col1 = find_position(square, a)
    row2, col2 = find_position(square, b)

    if row1 == row2:
        return square[row1][(col1 - 1) % 5] + square[row2][(col2 - 1) % 5]
    elif col1 == col2:
        return square[(row1 - 1) % 5][col1] + square[(row2 - 1) % 5][col2]
    else:
        return square[row1][col2] + square[row2][col1]


def encrypt(plaintext, keyword):
    square = generate_key_square(keyword)
    digraphs = prepare_plaintext(plaintext)
    ciphertext = ''.join([encrypt_pair(pair, square) for pair in digraphs])
    return ciphertext


def decrypt(ciphertext, keyword):
    square = generate_key_square(keyword)
    digraphs = [ciphertext[i:i + 2] for i in range(0, len(ciphertext), 2)]
    plaintext = ''.join([decrypt_pair(pair, square) for pair in digraphs])
    return plaintext


def print_square(square):
    for row in square:
        print(" ".join(row))


print("=== Example 1 ===")
print("Key: MONARCHY")
print("Plaintext: INSTRUMENTS")

key1 = "MONARCHY"
plain1 = "INSTRUMENTS"
cipher1 = encrypt(plain1, key1)
decrypted1 = decrypt(cipher1, key1)

print("Encrypted:", cipher1)
print("Decrypted:", decrypted1)

print("\n=== Example 2 ===")
print("Key: PLAYFAIR EXAMPLE")
print("Plaintext: HIDE THE GOLD IN THE TREE STUMP")

key2 = "PLAYFAIR EXAMPLE"
plain2 = "HIDE THE GOLD IN THE TREE STUMP"
cipher2 = encrypt(plain2, key2)
decrypted2 = decrypt(cipher2, key2)

print("Encrypted:", cipher2)
print("Decrypted:", decrypted2)
