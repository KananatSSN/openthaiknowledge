"""ข้อ 21 — Nat counts 4 and Palm 5 in turn, a cycle of 9: Nat has residues 1-4, Palm 5-8 and 0. 2024 ≡ 8 (Palm), 2025 ≡ 0 (Palm),
2563 ≡ 7 (Palm), 2568 ≡ 3 (Nat): only "Palm counts 2025" holds (option 2).

The answer is the true option. ``solve`` uses residues mod 9; ``check`` counts aloud.
"""

PARAMS = {"claims": (("Nat", 2024), ("Palm", 2025), ("Nat", 2563), ("Palm", 2568)), "turns": (4, 5)}
ANSWER = 2
VARIANTS = [{"turns": (3, 5)}, {"claims": (("Nat", 2024), ("Palm", 2026), ("Nat", 2564), ("Palm", 2568))}, {"turns": (4, 6)}]


def _pick(who, claims):
    hits = [i + 1 for i, (w, n) in enumerate(claims) if who(n) == w]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(claims=(("Nat", 2024), ("Palm", 2025), ("Nat", 2563), ("Palm", 2568)), turns=(4, 5)):
    cyc = sum(turns)
    return _pick(lambda n: "Nat" if 1 <= (n - 1) % cyc + 1 <= turns[0] else "Palm", claims)


def check(claims=(("Nat", 2024), ("Palm", 2025), ("Nat", 2563), ("Palm", 2568)), turns=(4, 5)):
    said = {}
    n, who = 1, 0
    top = max(c[1] for c in claims)
    while n <= top:
        for _ in range(turns[who]):
            said[n] = ("Nat", "Palm")[who]
            n += 1
        who = 1 - who
    return _pick(said.get, claims)
