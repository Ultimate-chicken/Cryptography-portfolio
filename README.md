Implementations of classical and modern cryptographic algorithms in pure Python, written from scratch with no cryptography libraries. The projects go from simple substitution ciphers up to a full DES block cipher and RSA with digital signatures and certificates, and include an attack on Diffie-Hellman key exchange.
 
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## Projects
 
| Project | What it is | Highlights |
|---|---|---|
| [**DES**](DES/) | Data Encryption Standard block cipher | Full 16-round Feistel network, key schedule and S-boxes built by hand. Verified against the standard DES test vector. PKCS#7 padding, hex output, unit tests |
| [**RSA**](RSA/) | Public-key cryptography with mock applications | Miller-Rabin primality testing, Extended Euclidean Algorithm, fast modular exponentiation, SHA-256 digital signatures, a certificate authority and challenge-response authentication. Writes a step-by-step trace of every value |
| [**Diffie-Hellman MITM**](key_exchange/) | Man-in-the-middle attack on key exchange | Shows how an attacker (Eve) sets up a separate shared key with Alice and with Bob, and why unauthenticated key exchange is unsafe |
| [**Classical ciphers**](classical/) | Caesar, monoalphabetic substitution, Vigenère, Vernam / one-time pad | Two implementations of the substitution cipher (array and dictionary), and a documented analysis of why a flawed XOR-mod-26 Vernam variant cannot decrypt |
 
---
 
## Concepts covered
 
- **Symmetric encryption:** substitution, polyalphabetic and XOR ciphers; block ciphers and Feistel networks
- **Public-key cryptography:** RSA key generation, modular inverses, the role of key size
- **Number theory:** Miller-Rabin probabilistic primality testing, Extended Euclidean Algorithm, square-and-multiply exponentiation
- **Integrity and authentication:** hashing (SHA-256), digital signatures, certificates, challenge-response
- **Key exchange and attacks:** Diffie-Hellman, man-in-the-middle
- **Engineering practice:** modular code, unit tests, known-answer testing, padding schemes, safe encoding of binary output
---
 
## Repository structure
 
```
cryptography-portfolio/
├── des/                    # DES block cipher, CLI driver and unit tests
├── rsa/                    # RSA, signatures, certificates, authentication trace
├── key-exchange/
│   └── diffie_hellman_Man-in-The-Middle.py
├── classical/
│   ├── caesar.py
│   ├── monoalphabetic.py
│   ├── vigenere.py
│   └── vernam_otp.py
├── LICENSE
└── README.md
```
 
DES & RSA projects have its own README explaining how the algorithm works and how to run it. All other scripts have their dedicated comments inside the code explaining it's limitations, functions and they all can be simply run through python.
 
---

## Security notes
 
The weaknesses below are deliberate and documented, because understanding why an algorithm fails is part of learning it:
 
| Algorithm | Why it is not secure |
|---|---|
| Caesar | Only 25 possible keys, so it can be brute-forced by hand |
| Monoalphabetic | Letter frequencies survive encryption, so frequency analysis breaks it |
| Vigenère | The repeating key can be found with the Kasiski examination, after which it falls to frequency analysis |
| Vernam / OTP | Perfectly secure *only* if the key is truly random, as long as the message, and never reused |
| DES | 56-bit effective key, brute-forced in 1998; ECB mode leaks patterns. Replaced by AES |
| RSA (this version) | Small demo keys and "textbook" RSA without OAEP/PSS padding |
| Diffie-Hellman (this version) | Unauthenticated exchange, which is exactly what the MITM demo exploits |
 
---
 
## About
 
Built by Max Rygan, a BSc Business Information Systems student at the University of Galway, as part of CSC 565 - Advanced Cryptography & Blockchain in University of North Carolina Wilmington. RSA & DES projects were developed with the help of Sima Jafarikhah, Assistant Professor in University of North Carolina Wilmington.

## License
 
Released under the [MIT License](LICENSE).
 
