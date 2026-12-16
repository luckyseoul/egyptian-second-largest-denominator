"""Independent checks of the finite and numerical parts of the Egyptian-fraction note."""
from fractions import Fraction as F
from math import log, sqrt, gcd, isqrt, prod, log2
import csv, random, sys
M0 = 2**6 * 3**3 * 5**2 * 7 * 11 * 13
assert M0 == 43243200
divs = [k for k in range(1, 76) if M0 % k == 0]
print("divisors of M0 up to 75:", len(divs), "sum of reciprocals:", float(sum(F(1, k) for k in divs)))
# subset sums of M0/k as a Python-int bitset, bits 0..3M0
top = 3 * M0
mask = (1 << (top + 1)) - 1
bits = 1
for k in divs:
    bits = (bits | (bits << (M0 // k))) & mask
lo = int(0.37 * M0) + 1
seg = bits >> lo
need = top - lo + 1
print("all integers in [", lo, ",", top, "] reachable:", seg & ((1 << need) - 1) == (1 << need) - 1)
# residue coverage for new primes
for p, t in [(17,5),(19,6),(23,6),(29,6),(31,6),(37,8)]:
    sums = {0}
    for i in range(1, t + 1):
        inv = pow(i, -1, p); sums |= {(s + inv) % p for s in sums}
    assert len(sums) == p, p
print("prime extensions cover all residues")
rise = sum(sum(F(1, i) for i in range(1, t+1)) / p for p, t in [(17,5),(19,6),(23,6),(29,6),(31,6),(37,8)]) + F(1,64) + F(2,54) + F(2,100) + F(2,42)
print("total rise:", float(rise), "< 0.73:", rise < F(73, 100))
# cost bounds
d = 6001
print("first-row cost at d=6001:", (300*log(200*d)/log(3) + 100)/(d-1))
Y = (3e9 - 1)/85
print("other-row cost at Y=", Y, ":", 5*(1.08/log(Y) + log2(Y)/sqrt(Y)))
# Dusart 6.9 check of 1.08 constant: pi(x) <= x/ln x (1+1.2762/ln x)
print("1+1.2762/log Y =", 1 + 1.2762/log(Y))
# M lower bound in last row
print("prod 11..37 /13440 =", prod([11,13,17,19,23,29,31,37]) / 13440)
# F bounds for K=85,150 (own implementation): max over d=b*q^v, b odd <=K, q odd prime
def primes(n):
    return [p for p in range(2, n + 1) if all(p % r for r in range(2, isqrt(p) + 1))]
def Fbound(K):
    best = 0
    ps = primes(K)
    for b in range(1, K + 1, 2):
        for q in [x for x in ps if x > 2] + ['big']:
            if q == 'big':
                dpr = {p for p in ps if b % p == 0}; R = prod(F(p, p-1) for p in dpr) * F(K+1, K)
            else:
                dpr = {p for p in ps if b % p == 0} | {q}; R = prod(F(p, p-1) for p in dpr)
            s = sum(F(1, k) for k in range(1, K+1) if all(k % p for p in dpr))
            val = R * s
            if val > best: best = val
    return best
for K in (85, 150):
    print("F bound K=%d: %.6f" % (K, float(Fbound(K))))
# probability budget at the three thresholds
for d, K in [(3e9, 85), (6e10, 150), (4e13, 400)]:
    Y = (d - 1)/K; lY = log(Y); w = Y**0.25
    stab = (log2(d) + 8*sqrt(d))*lY/Y
    sq = 12*sqrt(K)/(sqrt(Y) - 1)
    shared = (1.29*K*lY)**2*(1 + 6/sqrt(d))**2/Y
    small = 5.2/(w*log(w)) + 12/sqrt(d)
    print(f"d={d:.0e} K={K}: stabilizer err {stab:.4f}, h>= {1-stab:.3f} Y/logY, square {sq:.4f}, shared {shared:.4f}, small {small:.4f}, w={w:.2f}")
for K in (400,):
    lK = log(K); print("last row large-prime bound at K=400:", 2.16*(1.25*lK+1.8)/(4*lK+1.35))
