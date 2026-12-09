"""ข้อ 34 — the least N divisible by 2567 = 17 · 151 with 2024 = 2³ · 11 · 23 divisors is 2²² · 3¹⁰ · 5 · 17 · 151: the largest exponent
is 22.

The answer is the largest exponent in N. ``solve`` gives the required primes their factors of 2024 and the rest to the smallest other
primes in falling order; ``check`` runs a dynamic programme over every prime up to 200, minimising log N.
"""

import math
from functools import lru_cache
from itertools import product

PARAMS = {"n": 2567, "count": 2024}
ANSWER = 22
VARIANTS = [{"count": 2000}, {"count": 96}, {"n": 2023}]


def _factor(n):
    out, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def _primes(lim):
    return [p for p in range(2, lim + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def _divs(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def solve(n=2567, count=2024):
    req = _factor(n)
    others = [p for p in _primes(200) if p not in req]
    best = None

    def falling(R, cap):
        if R == 1:
            yield []
            return
        for f in sorted(_divs(R), reverse=True):
            if 2 <= f <= cap:
                for rest in falling(R // f, f):
                    yield [f] + rest

    choices = [[d for d in _divs(count) if d >= e + 1] for e in req.values()]
    for pick in product(*choices):
        if count % math.prod(pick):
            continue
        exps = {p: f - 1 for p, f in zip(req, pick)}
        for fs in falling(count // math.prod(pick), count):
            e2 = dict(exps)
            e2.update({p: f - 1 for p, f in zip(others, fs)})
            logn = sum(e * math.log(p) for p, e in e2.items())
            if best is None or logn < best[0] - 1e-9:
                best = (logn, max(e2.values()))
    return best[1]


def check(n=2567, count=2024):
    req = _factor(n)
    P = sorted(set(_primes(200)) | set(req))

    @lru_cache(maxsize=None)
    def best(i, R):
        if i == len(P):
            return (0.0, ()) if R == 1 else (math.inf, ())
        p, lo = P[i], req.get(P[i], 0)
        opts = []
        for d in _divs(R):
            if d - 1 >= lo:
                v, ex = best(i + 1, R // d)
                opts.append((v + (d - 1) * math.log(p), (d - 1,) + ex))
        return min(opts) if opts else (math.inf, ())

    _, ex = best(0, count)
    assert all(ex[P.index(p)] >= e for p, e in req.items())
    return max(ex)
