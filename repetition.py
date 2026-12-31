import numpy as np

rng = np.random.default_rng(0)
N = 100_000                      # experiments per noise level

# your table: (check A, check B) -> which bit to flip back
DECODER = {(0, 0): None, (1, 0): 0, (1, 1): 1, (0, 1): 2}

def simulate(p):
    failures = 0
    for _ in range(N):
        bits = (rng.random(3) < p).astype(int)   # start from 000, noise flips some bits
        check_a = int(bits[0] ^ bits[1])         # do bits 0 and 1 disagree?
        check_b = int(bits[1] ^ bits[2])         # do bits 1 and 2 disagree?
        fix = DECODER[(check_a, check_b)]
        if fix is not None:
            bits[fix] ^= 1                       # flip the suspect back
        failures += bits[0]                      # ended at 111 instead of 000
    return failures / N

def formula(p):
    return 3 * p**2 * (1 - p) + p**3

print("    p   simulated   formula")
for p in (0.01, 0.05, 0.1, 0.3, 0.5, 0.6):
    print(f"{p:5.2f}   {simulate(p):9.4f}   {formula(p):7.4f}")