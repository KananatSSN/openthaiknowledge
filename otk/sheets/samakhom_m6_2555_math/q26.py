"""ข้อ 26 — 2·2012 = n(2a₁ + n − 1) with factors of different parity; 503 is prime, so n = 8 and a₁ = 248.

``s`` is the 2012. The answer lists the first terms. ``check`` adds runs of numbers."""
PARAMS = {'s': 2012}
ANSWER = (248,)
VARIANTS = [{'s': 15}, {'s': 100}, {'s': 1000}]


def solve(s):
    return tuple(sorted((2 * s // n - n + 1) // 2 for n in range(2, 2 * s) if n * n < 2 * s and 2 * s % n == 0 and (2 * s // n - n) % 2))


def check(s):
    out, lo, hi, total = [], 1, 1, 1
    while lo <= s // 2:
        if total == s:
            out.append(lo)
        if total <= s:
            hi += 1
            total += hi
        else:
            total -= lo
            lo += 1
    return tuple(out)
