"""Own check of the 5,996 base witnesses and a random sample of the finite sieve statement."""
import csv, sys, random
from math import lcm, isqrt
path = sys.argv[1]
seen = set(); n = 0
with open(path) as f:
    for row in csv.reader(f):
        d, dens = int(row[0]), [int(x) for x in row[1:]]
        assert dens == sorted(set(dens)) and dens[-2] == d
        L = 1
        for x in dens: L = lcm(L, x)
        assert sum(L // x for x in dens) == L
        seen.add(d); n += 1
assert seen == set(range(5, 6001)), "missing indices"
print("CSV witnesses OK:", n)
# finite statement: exists j<=200 with P*(jn-1) <= (n-1)/75
def pstar_le(m, bound):
    # true iff every prime power exactly dividing m is <= bound
    p = 2
    while p * p <= m:
        if m % p == 0:
            e = 1
            while m % p == 0: m //= p; e *= p
            if e > bound: return False
        p += 1 if p == 2 else 2
    return m <= bound
def smallest_j(nv):
    b = (nv - 1) / 75
    for j in range(1, 201):
        if pstar_le(j * nv - 1, b): return j
    return None
random.seed(20261216)
# all odd n in 6001..450000 would be slow in pure Python; take every 37th
mx = 0
for nv in range(6001, 450001, 74):
    j = smallest_j(nv); assert j is not None, nv; mx = max(mx, j)
print("odd n sample (every 37th odd) up to 450000: max j", mx)
import sympy
cnt = 0; mx = 0
while cnt < 400:
    x = random.randrange(6001, 3_000_000_000)
    q = sympy.nextprime(x)
    if q > 3_000_000_000: continue
    j = smallest_j(q); assert j is not None, q; mx = max(mx, j); cnt += 1
for q in [3**k for k in range(8, 21)] + [5**k for k in range(6, 14)] + [7**k for k in range(5, 12)] + [sympy.prevprime(3_000_000_000)]:
    if 6001 <= q <= 3_000_000_000:
        j = smallest_j(q); assert j is not None, q; mx = max(mx, j)
print("random prime and prime-power sample: max j", mx)
