public_door,public_card = [int(x) for x in open("input.txt").read().strip().splitlines()]

'''
i= 1
val_door = val_card = 1
sub_door = sub_card = 7

while True:
    print(i)
    val_door *=sub_door
    val_door = val_door%20201227

    val_card *=sub_card
    val_card = val_card%20201227

    if val_door == public_door:
        val =  1
        for _ in range(i):
            val *=public_card
            val = val%20201227
        print(i,val)
    
    if val_card == public_card:
        val =  1
        for _ in range(i):
            val *=public_door
            val = val%20201227
        print(i,val)
        break
    i+=1
'''
''

import math
from collections import defaultdict

# -------------------------
# Number theory utilities
# -------------------------

def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1

def modinv(a, m):
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError("Inverse does not exist")
    return x % m

def factorize(n):
    factors = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.add(d)
            n //= d
        d += 1
    if n > 1:
        factors.add(n)
    return factors

# -------------------------
# Primitive root
# -------------------------

def primitive_root(p):
    assert p > 2
    phi = p - 1
    factors = factorize(phi)

    for g in range(2, p):
        if all(pow(g, phi // q, p) != 1 for q in factors):
            return g
    raise ValueError("No primitive root found")

# -------------------------
# Baby-step Giant-step
# -------------------------

def discrete_log(g, h, p):
    """
    Solve g^x = h mod p
    Returns x
    """
    n = int(math.isqrt(p - 1)) + 1

    table = {}
    e = 1
    for j in range(n):
        table[e] = j
        e = (e * g) % p

    g_inv_n = pow(modinv(g, p), n, p)
    gamma = h

    for i in range(n):
        if gamma in table:
            return i * n + table[gamma]
        gamma = (gamma * g_inv_n) % p

    raise ValueError("Discrete log not found")

# -------------------------
# Main solver
# -------------------------

def solve_exponents(a, c, p):
    if a % p == 0 or c % p == 0:
        raise ValueError("a and c must be non-zero mod p")

    g = primitive_root(p)

    alpha = discrete_log(g, a, p)
    gamma = discrete_log(g, c, p)

    # Solve alpha * b ≡ gamma * d (mod p-1)
    # Choose d = 1, solve for b if possible

    m = p - 1
    g1 = math.gcd(alpha, m)

    if gamma % g1 != 0:
        raise ValueError("No non-trivial solution exists")

    alpha_ = alpha // g1
    gamma_ = gamma // g1
    m_ = m // g1

    b = (gamma_ * modinv(alpha_, m_)) % m_

    return {
        "generator": g,
        "alpha": alpha,
        "gamma": gamma,
        "b": b,
        "d": 1,
        "check": pow(a, b, p) == pow(c, 1, p),
        "pow": pow(a, b, p)
    }

# -------------------------
# Example usage
# -------------------------

if __name__ == "__main__":
    p = 20201227  # 32-bit prime
    a = public_door
    c = public_card

    result = solve_exponents(a, c, p)
    print(result)

