"""ข้อ 6 — n(A ∩ B) = 4 + 5 − 7 = 2, so there are 2⁴ = 16 relations in A ∩ B, not 4. A − B has 2 members and B − A has 3: 2⁶ = 64. Only ข.

``sizes`` are n(A), n(B), n(A ∪ B); ``claims`` are 4 and 64. ``check`` builds the sets and counts by adding pairs one at a
time."""
PARAMS = {'sizes': (4, 5, 7), 'claims': (4, 64)}
ANSWER = 'ข'
VARIANTS = [{'claims': (16, 64)}, {'claims': (16, 32)}, {'sizes': (3, 4, 6), 'claims': (2, 32)}]


def solve(sizes, claims):
    a, b, u = sizes
    both = a + b - u
    facts = (2 ** (both * both), 2 ** ((a - both) * (b - both)))
    return ''.join(n for n, f, c in zip('กข', facts, claims) if f == c) or 'ไม่มี'


def check(sizes, claims):
    a, b, u = sizes
    A, B = set(range(a)), set(range(u - b, u))
    assert len(A | B) == u

    def relations(X, Y):
        found = {frozenset()}
        for pair in [(x, y) for x in X for y in Y]:
            found |= {r | {pair} for r in found}
        return len(found)
    facts = (relations(A & B, A & B), relations(A - B, B - A))
    return ''.join(n for n, f, c in zip('กข', facts, claims) if f == c) or 'ไม่มี'
