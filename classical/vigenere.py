def encrypt(plaintext, key):
    ciphertext = ""
    key_len = len(key)
    for i, char in enumerate(plaintext):
        key_char = key[i % key_len]

        if char.isupper():
            num_char = ord(char) - ord('A')
            num_key = ord(key_char.upper()) - ord('A')
            num_ct = (num_char + num_key) % 26
            ct_char = chr(num_ct + ord('A'))
            ciphertext += ct_char

        elif char.islower():
            num_char = ord(char) - ord('a')
            num_key = ord(key_char.lower()) - ord('a')
            num_ct = (num_char + num_key) % 26
            ct_char = chr(num_ct + ord('a'))
            ciphertext += ct_char
        else:
            ciphertext += char

    return ciphertext

def decrypt(ciphertext, key):
    plaintext = ""
    key_len = len(key)
    for i, char in enumerate(ciphertext):
        key_char = key[i % key_len]

        if char.isupper():
            num_char = ord(char) - ord('A')
            num_key = ord(key_char.upper()) - ord('A')
            num_pt = (num_char - num_key + 26) % 26
            pt_char = chr(num_pt + ord('A'))
            plaintext += pt_char

        elif char.islower():
            num_char = ord(char) - ord('a')
            num_key = ord(key_char.lower()) - ord('a')
            num_pt = (num_char - num_key + 26) % 26
            pt_char = chr(num_pt + ord('a'))
            plaintext += pt_char
        else:
            plaintext += char

    return plaintext

print(encrypt("MATTER OF LIFE", "KEY"))
print(decrypt(encrypt("MATTER OF LIFE", "KEY"), "KEY"))
