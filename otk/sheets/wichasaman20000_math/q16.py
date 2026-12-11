"""ข้อ 16 — 95 viewers like at least one kind; 50 + 40 − 25 = 65 like music or sport, so 95 − 65 = 30 like drama only.

The answer is |drama only|. ``check`` fills a Venn diagram region by region (the "at most two" rule
empties the triple region) and counts the drama-only region."""

PARAMS = {'total': 100, 'none': 5, 'music': 50, 'sport': 40, 'both_ms': 25}
ANSWER = 30
VARIANTS = [{'none': 10}, {'music': 60, 'sport': 30, 'both_ms': 20}, {'total': 80, 'none': 0}]


def solve(total=100, none=5, music=50, sport=40, both_ms=25):
    return (total - none) - (music + sport - both_ms)


def check(total=100, none=5, music=50, sport=40, both_ms=25):
    m_only, s_only, ms = music - both_ms, sport - both_ms, both_ms   # no one likes all three
    # music- and sport-lovers who also like drama are already inside m_only / s_only
    return total - none - m_only - s_only - ms
