# Vernam cipher / One-Time Pad (OTP)
# every character of the plaintext is XORed with a character of the key
# XOR is symmetric: (p ^ k) ^ k = p, so the same function both encrypts and decrypts
#
# this file contains:
#   1. xor helper
#   2. the first (flawed) letters-only version, kept to show why it does not work
#   3. the fixed version - a real one-time pad with a random key from the secrets module
#
# ciphertext and key are shown in hex, because XOR often produces unprintable characters

import secrets


# ---------------------------------------------------------------
# 1. XOR HELPER
# ---------------------------------------------------------------

def xor(char1, char2):
    return ord(char1) ^ ord(char2)

# e.g. xor('M', 'V') = 77 ^ 86 = 27


# ---------------------------------------------------------------
# 2. FLAWED VERSION (letters only, XOR + mod 26)
# ---------------------------------------------------------------

def encrypt_mod26(plaintext, key):
    ciphertext = ""
    for i in range(len(plaintext)):
        pt_char = plaintext[i]
        key_char = key[i]

        if pt_char.isupper():
            num_char = ord(pt_char) - 65
            num_key = ord(key_char.upper()) - 65
            num_ct = (num_char ^ num_key) % 26
            ct_char = chr(num_ct + 65)
            ciphertext += ct_char

        elif pt_char.islower():
            num_char = ord(pt_char) - 97
            num_key = ord(key_char.lower()) - 97
            num_ct = (num_char ^ num_key) % 26
            ct_char = chr(num_ct + 97)
            ciphertext += ct_char
        else:
            ciphertext += pt_char

    return ciphertext

# the problem with this function is that it does not decrypt properly even though XOR is symmetric.
# in instance, when we encrypt "OAK" with "SON" we get "COH", but when we encrypt "COH" with "SON" we get "QAK" instead of "OAK"
# the reason is that the modulo 26 operation is not reversible, so we lose information during encryption
# i.e. "O" is 14 and "S" is 18, 14 XOR 18 = 28, and 28 mod 26 = 2 which is "C"
# to decrypt we perform the same operation: "C" is 2, 2 XOR 18 = 16 which is "Q", not "O"
# XOR of two letters (0-25) can give values up to 31, so mod 26 maps different results onto the same letter
# hence modulo destroys the symmetry of XOR and by that the idea of the cipher itself.
# to fix this we need to remove the modulo operation and work with full bytes instead of just letters.
# besides, XOR operation works on bits, so it won't be possible to restrict the output to letters


# ---------------------------------------------------------------
# 3. FIXED VERSION - ONE-TIME PAD
# ---------------------------------------------------------------

def generate_key(length):
    # random key of the same length as the message, from a cryptographically secure source
    return secrets.token_bytes(length)


def vernam(data, key):
    # the key is at least as long as the message
    if len(key) < len(data):
        raise ValueError("The key is shorter than the message. It must be of equal or greater length.")

    result = bytearray()
    for p, k in zip(data, key):
        result.append(p ^ k)

    return bytes(result)


def encrypt(plaintext):
    # PART I - convert text to bytes and generate a random key
    data = plaintext.encode("utf-8")
    key = generate_key(len(data))

    # PART II - XOR every byte with the key
    ciphertext = vernam(data, key)

    return ciphertext.hex(), key.hex()


def decrypt(ciphertext_hex, key_hex):
    # decryption and encryption are the same for XOR
    plaintext = vernam(bytes.fromhex(ciphertext_hex), bytes.fromhex(key_hex))
    return plaintext.decode("utf-8")


def main():
    user_decision = input("Do you want to encrypt message? (yes/no if you want to decrypt): ").strip().lower()

    if user_decision == "yes":
        user_encrypt = input("Enter text to encrypt: ")
        ciphertext, key = encrypt(user_encrypt)

        # PART III - show the result
        print("Plaintext:", user_encrypt)
        print("Ciphertext (hex):", ciphertext)
        print("Key (hex):", key)
        print("Keep the key secret and never use it again - reusing a one-time pad breaks it.")
    elif user_decision == "no":
        user_decrypt = input("Enter ciphertext (hex): ").strip()
        user_key = input("Enter key (hex): ").strip()
        print("Decrypted:", decrypt(user_decrypt, user_key))
    else:
        print("Please enter yes or no")


if __name__ == "__main__":
    main()
