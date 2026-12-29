"""ข้อ 2 — 2ᵃ − 2ᶜ = 63 is odd, so C = ∅ and |A| = 6; then |B| = 5: 1 + 32 + 6 + 5 = 44.

``check`` runs through all sizes."""
PARAMS = {'diff': 63, 'total': 96}
ANSWER = 44
VARIANTS = [{'diff': 127, 'total': 160}]


def solve(diff=63, total=96):
    a = (diff + 1).bit_length() - 1
    b = (total - 2 ** a).bit_length() - 1
    return 1 + 2 ** b + a + b


def check(diff=63, total=96):
    hits = [(a, b, c) for a in range(1, 12) for b in range(12) for c in range(12)
            if 2 ** a - 2 ** c == diff and 2 ** a + 2 ** b == total]
    assert len(hits) == 1 and hits[0][2] == 0
    a, b, _ = hits[0]
    return 2 ** 0 + 2 ** b + a + b
