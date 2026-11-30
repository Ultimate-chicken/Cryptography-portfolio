import random
from rsa_prereqs import get_prime, ee_alg, fast_mod_exp
from rsa_output import output_keygen

# generates a new RSA public and private key pair
def key_gen(size: int) -> ((int, int), (int, int)): 
    p = get_prime(size // 2)
    q = get_prime(size // 2)
    n = p * q
    ttnt = (p - 1) * (q - 1)
    e = random.randrange(3, p-1)
   
   # ensure e and ttnt are coprime
    while ee_alg(e, ttnt)[0] != 1:
        e = random.randrange(3, p-1)

    # compute d, the modular inverse of e mod ttnt
    d = ee_alg(e, ttnt)[1] % ttnt
    output_keygen(p, q, n, ttnt, e, d)
    
    return ((n, e), (n, d))

# encrypts or decrypts a message using the provided key
def encrypt(message: int, key: (int, int)) -> int:
    n, e = key
    cipher = fast_mod_exp(message, e, n)

    return cipher
