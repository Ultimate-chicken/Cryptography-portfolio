# global variables
LOWER_OFFSET = 97 # ascii 'a' (we don't use chr() to avoid magic numbers)
UPPER_OFFSET = 65 # ascii 'A'

user_plaintext = input("Please Enter text you'd like to cipher (or leave empty for default): ")
default_plaintext = "INDUSTRIAL REVOLUTION and it's consequences have been..."
key = 24 # how many letters to shift by

# user either leaves input empty or provides their own text
if user_plaintext.strip(): # if there is some characters, use them
    text_to_encrypt = user_plaintext
    print("Using your text: " + text_to_encrypt)
else: # if leaves empty, use default
    text_to_encrypt = default_plaintext
    print("Using default text: " + text_to_encrypt)

# baseline encryption function
def encrypt(plaintext, key):
    ciphertext = " "
    for char in plaintext:
        # check if character is uppercase letter
        if (ord(char) >= ord('A')) and (ord(char) <= ord('Z')):
            char = ord(char) - UPPER_OFFSET # convert to 0-25 range
            char = (char + key) % 26 # En​(x)=(x+n)mod 26                 
            char = char + UPPER_OFFSET # convert back to ASCII range
            ciphertext += chr(char) # add each encrypted character to ciphertext variable
        # check if character is lowercase letter
        elif (ord(char) >= ord('a')) and (ord(char) <= ord('z')):
            char = ord(char) - LOWER_OFFSET # same logic as above
            char = (char + key) % 26
            char = char + LOWER_OFFSET
            ciphertext += chr(char)
        else:
            ciphertext += char

    return ciphertext

# ciphertext variable uses freshly generated ciphered text to be decrypted later
ciphertext = encrypt(text_to_encrypt, key)

# slightly modified encryption function to decrypt encrypted text
def decrypt(ciphertext, key):
    plaintext = " "
    for char in ciphertext:
        if (ord(char) >= ord('A')) and (ord(char) <= ord('Z')):
            char = ord(char) - UPPER_OFFSET
            char = (char - key) % 26 # En​(x)=(x-n)mod 26 same logic but now we shifting back
            char = char + UPPER_OFFSET
            plaintext += chr(char)
        elif (ord(char) >= ord('a')) and (ord(char) <= ord('z')):
            char = ord(char) - LOWER_OFFSET
            char = (char - key) % 26
            char = char + LOWER_OFFSET
            plaintext += chr(char)
        else:
            plaintext += char

    return plaintext

print("Ciphered text: " + encrypt(text_to_encrypt, key))
print("De-ciphered text: " + decrypt(ciphertext, key))
