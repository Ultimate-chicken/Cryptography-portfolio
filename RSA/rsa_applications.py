import random
from rsa_core import key_gen, encrypt
from rsa_output import dig_sig_output, dig_cert_output, authentication_output 
import hashlib

# creates a digital certificate by signing a user's name and public key
def dig_sig(message: str, priv_key: (int, int)) -> str:

    # create SHA-256 hash of the message
    hash = hashlib.sha256(bytes(message, 'utf-8')).digest()

    # convert hash to integer and sign it
    hash_int = int.from_bytes(hash, byteorder='big')

    # sign the hash integer with the private key
    signature = encrypt(hash_int, priv_key)

    # output the digital signature details
    dig_sig_output(message, hash, hash_int, str(signature))

    return str(signature)
    
# creates a digital certificate by signing a users name and public key   
def dig_cert(name: str, pub_key: (int, int), signing_key: (int, int)) -> str:

    # create the message to be signed
    message = name + " " + str(pub_key)

    # create the digital signature
    signature = dig_sig(message, signing_key)

    # output the digital certificate details
    dig_cert_output(message, signing_key, signature)
    
    return message + " " + signature

# authentication process
def authentication(name: str, pub_key: (int, int), priv_key: (int, int), signing_key: (int, int), verification_key: (int, int)) -> bool:

    # create digital certificate`
    certificate = dig_cert(name, pub_key, signing_key)

    # verify the certificate by decrypting the signature
    verification_num = random.randint(1, pub_key[0] - 1)

    # sign the verification number with the private key
    encrypted_num = encrypt(verification_num, priv_key)

    # decrypt the signed number with the public key
    decrypted_num = encrypt(encrypted_num, pub_key)

    # output the authentication details
    authentication_output(name, pub_key, priv_key, signing_key, verification_key, certificate, verification_num, encrypted_num, decrypted_num)
    
    # check if the original number matches the decrypted number
    return verification_num == decrypted_num
