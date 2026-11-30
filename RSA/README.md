# RSA & Mock Authentication Demo in Python

A pure-Python implementation of RSA key generation, modular arithmetic prerequisites, digital signatures, digital certificates, and an authentication trace demo using only the Python standard library.

## Project Structure

- `rsa_prereqs.py` — Fast modular exponentiation (`fast_mod_exp`), Miller-Rabin primality testing (`mr_test`, `get_prime`), and the Extended Euclidean Algorithm (`ee_alg`).
- `rsa_core.py` — RSA key generation (`key_gen`) and modular exponentiation (`encrypt`).
- `rsa_applications.py` — Mock applications for digital signatures (`dig_sig`), digital certificates (`dig_cert`), and authentication (`authentication`).
- `rsa_output.py` — Console and file trace-logging helpers (`output_*` functions).
- `rsa_main.py` — Runs the end-to-end demo and writes execution output to `rsa_trace.txt`.

## How to Run

1. **Ensure all project files are in the same directory:** Keep `rsa_main.py`, `rsa_core.py`, `rsa_prereqs.py`, `rsa_applications.py`, and `rsa_output.py` together.
2. **Run the main program:** Execute `rsa_main.py` from your terminal or editor.
3. **Done:** Watch the step-by-step progress printed to the console and inspect the full trace generated in rsa_trace.txt

## Notes

1. Small key sizes (such as 128-bit and 32-bit keys in rsa_main.py) and unpadded RSA operations are for learning and demonstration only—do not use this code to protect real data.

2. Running rsa_main.py creates or overwrites rsa_trace.txt in the working directory.

3. If you need more customization - edit rsa_main.py to change key bit sizes, actor names, or test functions in rsa_applications.py directly
