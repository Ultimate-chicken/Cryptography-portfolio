# DES Encryption & Decryption in Python

A pure-Python implementation of the **Data Encryption Standard (DES)** algorithm with a command-line driver and unit tests. No external packages are required beyond the Python standard library.

## Project Structure

- `des.py` — Core encryption/decryption pipeline, 16-round Feistel network, S-box substitution, and PKCS#7 padding/unpadding.
- `des_constants.py` — Standard DES permutation tables, expansion table, shift schedule, and S-boxes.
- `des_keygen.py` — Generates sixteen 48-bit round keys from a 64-bit key.
- `des_shared.py` — Shared bit-permutation helper function (`permutate`).
- `des_driver.py` — Interactive CLI program for encrypting or decrypting text files.
- `des_test.py` — Unit tests covering consistency and round-trip encryption/decryption.

## How to Run

1. **Create your message file:** Create `message.txt` (or another file name of your choice) containing the text you want to encrypt or decrypt.
2. **Generate a 64-bit key and save it:** Generate a 64-bit key in Python using:
   `import secrets
   secrets.randbits(64)`
   Save the resulting integer into `key.txt` (or any file name you prefer).
3. **Run the driver:** Execute `des_driver.py` and follow the on-screen prompts for the input message file, key file, mode (e to encrypt, d to decrypt), and output file name (use .txt)
4. **Done:** Your encrypted (hexadecimal) or decrypted output is written to the specified output file.

## Running Tests

To run the unit test suite:

`python -m unittest des_test.py`

## Notes

1. DES is a legacy cipher and is not recommended for protecting sensitive production data. Educational uses only.

2. Encryption outputs hexadecimal text so it can be safely stored in a text file; decryption expects valid hex ciphertext and the matching 64-bit integer key.
