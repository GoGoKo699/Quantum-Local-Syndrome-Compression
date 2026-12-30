"""Exact finite mask enumeration and independent noisy comparison."""

from fractions import Fraction
from itertools import combinations
from math import comb


n = 6
cases = 0
for w in range(1, n + 1):
    for k in range(1, n + 1):
        hits = plain_hits = 0
        for support in combinations(range(n), w):
            plain_hits += sum(i < k for i in support) % 2
            for mask in range(2**w):
                hits += sum(i < k and (mask >> j) & 1 for j, i in enumerate(support)) % 2
        actual = Fraction(hits, comb(n, w) * 2**w)
        expected = (1 - Fraction(comb(n - k, w), comb(n, w))) / 2
        assert actual == expected and actual > 0
        if w == n and k == 2:
            assert plain_hits == 0 and actual == Fraction(1, 2)
        cases += 1

# With p=1/10 the Bhattacharyya coefficient is exactly 3/5.
p = Fraction(1, 10)
for d in range(81):
    tail = sum(comb(d, j) * p**j * (1-p)**(d-j)
               for j in range((d + 1) // 2, d + 1))
    assert tail <= Fraction(3, 5)**d
print(f"{cases} mask laws and 81 exact confusion tails. OK")
