"""ข้อ 22 — ⟨odd n⟩ = n mod 5 for n = 15, 17, …, 99 and [even n] = n mod 4 for n = 16, 18, …, 98: the total is 128.

The answer is the sum. ``solve`` uses whole periods; ``check`` adds term by term."""

PARAMS = {'lo': 15, 'hi': 99, 'm1': 5, 'm2': 4}
ANSWER = 128
VARIANTS = [{'hi': 59}, {'m1': 3}, {'lo': 11, 'm2': 6}]


def solve(lo=15, hi=99, m1=5, m2=4):
    odd = [n for n in range(lo, hi + 1) if n % 2 == lo % 2]
    even = [n for n in range(lo + 1, hi + 1) if n % 2 != lo % 2]
    def per(ns, m):
        # residues repeat with period m (as ns step by 2)
        cyc = [x % m for x in ns[:m]]
        full, rest = divmod(len(ns), m)
        return full * sum(cyc) + sum(cyc[:rest])
    return per(odd, m1) + per(even, m2)


def check(lo=15, hi=99, m1=5, m2=4):
    return sum((n % m1) if (n - lo) % 2 == 0 else (n % m2) for n in range(lo, hi + 1))
