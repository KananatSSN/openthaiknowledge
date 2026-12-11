"""ข้อ 18 — everyone is in at least one club and 220 are in art only, so 280 are in Thai or Western music:
|T| = 280 − |W| + |T ∩ W| ≥ 280 − 100 + 90 = 270.

The answer is the least possible |T|. ``check`` tries every allowed |W| (from |T ∩ W| to the cap)."""

PARAMS = {'total': 500, 'art_only': 220, 'both': 90, 'w_cap': 100}
ANSWER = 270
VARIANTS = [{'w_cap': 150}, {'total': 400, 'art_only': 100}, {'both': 60, 'w_cap': 60}]


def solve(total=500, art_only=220, both=90, w_cap=100):
    return (total - art_only) - w_cap + both


def check(total=500, art_only=220, both=90, w_cap=100):
    music = total - art_only
    return min(music - w + both for w in range(both, w_cap + 1))
