# Monoalphabetic substitution cipher
# every letter of the alphabet is replaced with a letter from the key, e.g. with the key below A -> H, B -> T, C -> K...
# the cipher is implemented in two ways:
#   1. array approach - the key is a string and we use the letter's position in the alphabet as an index
#   2. dictionary approach - the key is turned into a dictionary {plain letter: cipher letter}
# both give the same result, the dictionary approach is simpler to read and faster to decrypt

import sys

# defining the alphabet
alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

# default key, used if no key file is provided
DEFAULT_KEY = "HTKCUOISJYARGMZNBVFPXDLWQE"
default_plaintext = "HELLO SIMPLE SUB CIPHER"


# taking the key from a file, pass the path as an argument: python monoalphabetic.py key.txt
def load_key(path):
    with open(path, 'r') as file:
        key_chars = file.read().replace('\n', '').replace(' ', '').upper()
    # error handling for invalid alphabet or duplicates in the file
    validate_key(key_chars)
    return key_chars


def validate_key(key_chars):
    # key must contain each of the 26 letters exactly once
    if len(key_chars) != 26 or set(key_chars) != set(alphabet):
        raise ValueError("key must contain each of the 26 letters A-Z exactly once")


# ---------------------------------------------------------------
# 1. ARRAY APPROACH
# ---------------------------------------------------------------

# baseline encryption function
def encrypt_array(plaintext, key):
    ciphertext = ""
    for char in plaintext:
        char = char.upper()
        # only letters A-Z are encrypted (accented letters like é are kept unchanged)
        if char in alphabet:
            ciphertext += key[(ord(char) - 65)]
        else:
            ciphertext += char
    return ciphertext


def decrypt_array(ciphertext, key):
    plaintext = ""
    for char in ciphertext:
        char = char.upper()
        if char in alphabet:
            # the idea is to find the index of the character in the key and map it back to the alphabet
            char_index = key.find(char)
            plaintext += alphabet[char_index]
        else:
            # keep non-alphabetic characters unchanged
            plaintext += char
    return plaintext


# ---------------------------------------------------------------
# 2. DICTIONARY APPROACH
# ---------------------------------------------------------------

def make_keys(key_chars):
    # for every character in the alphabet assign character from the key
    enc_key = {alphabet[i]: key_chars[i] for i in range(26)}
    # creating the decryption key by reversing characters in the encryption key
    dec_key = {cipher_char: plain_char for plain_char, cipher_char in enc_key.items()}
    return enc_key, dec_key


def encrypt_dict(plaintext, enc_key):
    ciphertext = ""
    for char in plaintext:
        char = char.upper()
        if char in enc_key:
            ciphertext += enc_key[char]
        else:
            ciphertext += char
    return ciphertext


def decrypt_dict(ciphertext, dec_key):
    plaintext = ""
    for enc_char in ciphertext:
        enc_char = enc_char.upper()
        if enc_char in dec_key:
            plaintext += dec_key[enc_char]
        else:
            plaintext += enc_char
    return plaintext


def main():
    # use the key file if one is given, otherwise use the default key
    if len(sys.argv) > 1:
        key_chars = load_key(sys.argv[1])
    else:
        key_chars = DEFAULT_KEY
        validate_key(key_chars)

    print("Your current key is: " + key_chars)
    enc_key, dec_key = make_keys(key_chars)

    user_decision = input("Do you want to encrypt message? (yes/no if you want to decrypt): ").strip().lower()

    if user_decision == "yes":
        user_encrypt = input("Enter text to encrypt (or leave empty for default): ")
        # user either leaves input empty or provides their own text
        if not user_encrypt.strip():
            user_encrypt = default_plaintext
            print("Using default text: " + user_encrypt)
        print("Ciphertext: " + encrypt_dict(user_encrypt, enc_key))
    elif user_decision == "no":
        user_decrypt = input("Enter text to decrypt: ")
        print("Plaintext: " + decrypt_dict(user_decrypt, dec_key))
    else:
        print("Please enter yes or no")


if __name__ == "__main__":
    main()
