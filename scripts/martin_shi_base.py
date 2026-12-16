"""Generate and independently check Martin–Shi witnesses for 5 <= d <= 6000.

Use Python 3.8+ and no external packages.
    python3 martin_shi_base.py
    python3 martin_shi_base.py --write martin_shi_witnesses.csv
    python3 martin_shi_base.py --verify martin_shi_witnesses.csv

The headerless CSV has one row per d, with d followed by every denominator
in strictly increasing order. The last two denominators are d and a number
larger than d. Verification uses an integer common denominator.
"""
import argparse
import csv
from math import gcd, isqrt


def divisors(n):
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            yield i
            if i * i != n:
                yield n // i


def try_tail(d, j, k):
    """Choose d and dc as final terms, then fill 1 - j/c by a subset sum."""
    c = j * d - 1
    scale = k * c
    target = k * (c - j)
    pieces = sorted(e for e in divisors(scale) if 1 < scale // e < d)
    if sum(pieces) < target:
        return None

    # In reachable[i], bit s records whether the first i pieces can sum to s.
    reachable = [1]
    mask = (1 << (target + 1)) - 1
    for i, e in enumerate(pieces):
        previous = reachable[-1]
        reachable.append((previous | (previous << e)) & mask)
        if reachable[-1] >> target:
            row = [d, d * c]
            for h in range(i, -1, -1):
                x = pieces[h]
                if target >= x and (reachable[h] >> (target - x)) & 1:
                    row.append(scale // x)
                    target -= x
            if target:
                raise ArithmeticError("Subset reconstruction failed")
            return tuple(sorted(row))
    return None


def generate():
    table = {}
    for d in range(5, 6001):
        if d == 6:
            row = (2, 4, 6, 12)
        elif d == 15:
            row = (2, 4, 6, 15, 60)
        elif d >= 10 and d % 2 == 0:
            row = (2,) + tuple(2 * x for x in table[d // 2])
        else:
            row = next((r for j in range(1, 20)
                        for k in (1, 2, 3, 4, 6, 8, 12, 16)
                        if (r := try_tail(d, j, k)) is not None), None)
            if row is None:
                raise ArithmeticError(f"No witness found for d={d}")
        table[d] = row
        yield (d,) + row


def verify(records):
    """Check every required index and exact reciprocal sum, without searching."""
    expected = 5
    longest = largest = 0
    for record in records:
        d, *row = record
        if d != expected or d > 6000:
            raise ValueError(f"Expected d={expected}, found {d}")
        if len(row) < 2 or row[-2] != d or row[0] <= 1:
            raise ValueError(f"Invalid second-largest denominator or sign at {d}")
        if any(a >= b for a, b in zip(row, row[1:])):
            raise ValueError(f"Denominators must be strictly increasing at {d}")
        scale = 1
        for x in row:
            scale = scale // gcd(scale, x) * x
        if sum(scale // x for x in row) != scale:
            raise ValueError(f"Reciprocals do not sum to one at {d}")
        expected += 1
        longest = max(longest, len(row))
        largest = max(largest, row[-1])
    if expected != 6001:
        raise ValueError(f"Data end before d={expected}")
    print("Verified all 5,996 indices from 5 through 6,000.")
    print(f"Maximum number of terms = {longest}")
    print(f"Maximum denominator = {largest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", metavar="FILE", help="generate, verify, and save CSV")
    group.add_argument("--verify", metavar="FILE", help="check CSV without generating")
    args = parser.parse_args()
    if args.verify:
        with open(args.verify, newline="", encoding="ascii") as src:
            verify(tuple(map(int, r)) for r in csv.reader(src))
    else:
        rows = list(generate())
        verify(rows)
        if args.write:
            with open(args.write, "w", newline="", encoding="ascii") as dst:
                csv.writer(dst, lineterminator="\n").writerows(rows)


if __name__ == "__main__":
    main()
