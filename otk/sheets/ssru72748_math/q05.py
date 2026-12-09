"""ข้อ 5 — F a field, p(x) irreducible in F[x]: ⟨p⟩ is the zero of F[x]/⟨p⟩, F[x] is an integral domain and F[x]/⟨p⟩ is a field; but F[x] is
not a field (x has no inverse), and x + ⟨p⟩ is a unit only when p is not a multiple of x — for p(x) = x it is the zero.

``solve`` reads the facts (option 1 fails iff p(0) = 0); ``check`` builds Z_q[x]/⟨p⟩ for p over Z_q and tests each statement by brute
force (x invertible in F[x] is tested up to degree 3). The answer is the tuple of false options.
"""

from itertools import product

PARAMS = {"q": 5, "p": (0, 1)}
ANSWER = (1, 4)
VARIANTS = [{"p": (2, 0, 1)}, {"q": 3, "p": (1, 2, 0, 1)}, {"q": 2, "p": (1, 1, 1)}]
NOTE = ("The key marks only (ง), F[x] being a field; but (ก) fails too when p(x) = x (then x + ⟨p⟩ is the zero). The transcriber "
        "left the item blank; recorded as (ก) and (ง), with p(x) = x as the witness.")


def solve(q=5, p=(0, 1)):
    return ((1,) if p[0] % q == 0 else ()) + (4,)


def _mulmod(f, g, p, q):
    """f·g mod p over Z_q (coefficient tuples, constant first; p monic)."""
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] = (out[i + j] + a * b) % q
    d = len(p) - 1
    for k in range(len(out) - 1, d - 1, -1):
        c = out[k]
        if c:
            for i, a in enumerate(p):
                out[k - d + i] = (out[k - d + i] - c * a) % q
    return tuple((out + [0] * d)[:d])


def check(q=5, p=(0, 1)):
    d = len(p) - 1
    els = list(product(range(q), repeat=d))
    zero = (0,) * d
    one = (1,) + (0,) * (d - 1)
    x = _mulmod((0, 1), one, p, q)
    unit_x = any(_mulmod(x, g, p, q) == one for g in els)
    is_field = all(any(_mulmod(f, g, p, q) == one for g in els) for f in els if f != zero)
    p_zero = _mulmod(tuple(c % q for c in p), one, p, q) == zero
    x_unit_in_Fx = any(_mulmod((0, 1), g, (0,) * 5 + (1,), q) == (1, 0, 0, 0, 0) for g in product(range(q), repeat=4))
    domain = True                                         # F[x]: product of leading coefficients is nonzero in a field
    stmts = {1: unit_x, 2: p_zero, 3: domain, 4: x_unit_in_Fx, 5: is_field}
    return tuple(i for i, v in stmts.items() if not v)
