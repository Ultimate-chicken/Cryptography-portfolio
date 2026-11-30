import random

# A = g^a mod p
# B = g^b mod p
# K = B^a mod p alices calculation
# K = A^b mod p bobs calculation
# (g^b)^a ≡ (g^a)^b ≡ g^(ab) mod p

p = 64600528537885518350821894107704205170493465510929
g = 11

a = random.randint(2, p - 2) # Alice's secret value
b = random.randint(2, p - 2) # Bob's secret value
x = random.randint(2, p - 2) # Eve's secret value for Alice
y = random.randint(2, p - 2) # Eve's secret value for Bob

print(f"{a} Alice's secret value")
print(f"{b} Bob's secret value")
print(f"{x} Eve's secret value for Alice")
print(f"{y} Eve's secret value for Bob")

# Alice's public number
A = pow(g, a, p)
print(f"Alice's public value = {A}")

# Eve's public value to send to Alice
B_eve = pow(g, y, p)
print(f"Eve's public value using y = {B_eve}")

# Shared secret key between Alice and Eve
shared_key_alice_eve = pow(B_eve, a, p)
print(f"Alice's & Eve's shared key = {shared_key_alice_eve}")

# Eve's public value to send to Bob
A_eve = pow(g, x, p)
print(f"Eve's public value using x = {A_eve}")

# Bob's public number
B = pow(g, b, p)
print(f"Bob's public value = {B}")

# Shared secret key between Eve and Bob
shared_key_eve_bob = pow(B, x, p)
print(f"Eve's & Bob's shared key = {shared_key_eve_bob}")
