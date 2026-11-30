import random

def fast_mod_exp(base: int, power: int, modulus: int) -> int:
    
    result = 1
   
   # perform modular exponentiation
    while power > 0:
        if (power % 2) == 1:
            result = (result * base) % modulus
        power = power // 2
        base = (base * base) % modulus
    return result

# performs one(!) round of the Miller-Rabin primality test
def mr_test(number: int, base: int) -> bool:
    s = 0
    t = number - 1
    while t % 2 == 0 and t > 0:
        t //= 2
        s += 1
    if fast_mod_exp(base, t, number) == 1:
        return True
    for i in range(0, s):
        if fast_mod_exp(base, (2**i) * t, number) == number - 1:
            return True
    return False

# finds a probable prime number of a specific bit size using the Miller-Rabin test
def get_prime(size:int) -> int:
    passed = False
    prime = 0

    # keep generating random numbers until one passes the Miller-Rabin test
    while passed == False:
        passed = True
        prime = random.getrandbits(size)
        bases = random.sample(range(2, 1001), 10)
        for base in bases:
            if mr_test(prime, base) == False:
                passed = False
                break
    return prime

# implements the Extended Euclidean Algorithm to find the modular inverse
def ee_alg(a: int, b:int) -> (int, int, int):
    q_prev = None
    r_prev = a
    s_prev = 1
    t_prev = 0

    q_curr = a // b
    r_curr = b
    s_curr = 0
    t_curr = 1
    
    while r_curr > 1:
            
            q_prev = q_curr = r_prev // r_curr 
            r_prev, r_curr = r_curr, r_prev % r_curr
            
            if r_curr == 0:
                return (r_prev, None, None)
            
            s_prev, s_curr = s_curr, s_prev - s_curr * q_prev
            t_prev, t_curr = t_curr, t_prev - t_curr * q_prev

    return r_curr, s_curr%b, t_curr%a




    
