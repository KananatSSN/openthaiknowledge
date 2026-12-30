"""ข้อ 18 — P(A ∩ B) = 0.2, so P(A ∪ B ∪ C) = 1.2 − x ≥ 0.85 gives x ≤ 0.35, and x ≥ P(A ∩ B ∩ C) = 0.2.

The paper prints P(A ∩ B) = 0.3, which contradicts P(A ∪ B) = 0.8; it is read as P(A ∩ C). ``check`` runs through the
regions of the diagram in hundredths; u is the bound 0.85 in hundredths."""
PARAMS = {'u': 85}
ANSWER = (0.2, 0.35)
VARIANTS = [{'u': 95}]


def solve(u=85):
    return 0.2, (60 + 40 + 50 - 20 - 30 + 20 - u) / 100


def check(u=85):
    good = []
    for x in range(0, 41):
        only_bc = x - 20
        only_ab, only_ac = 60 + 40 - 80 - 20, 30 - 20
        a, b, c = 60 - 20 - only_ab - only_ac, 40 - 20 - only_ab - only_bc, 50 - 20 - only_ac - only_bc
        parts = (only_bc, only_ab, only_ac, a, b, c)
        if min(parts) >= 0 and u <= sum(parts) + 20 <= 100:
            good.append(x)
    return min(good) / 100, max(good) / 100
