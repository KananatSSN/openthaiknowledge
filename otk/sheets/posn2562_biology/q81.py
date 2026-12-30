"""Q81: an F1 plant makes two kinds of egg, each with chance one half, not one (ข is false)."""

PICTURE = {
    'mixed': 'mixed',
    'tall': 'tall',
    'short': 'short',
    'pooled': 'pooled',
}
# bag: egg cells (with T, with t)
FACTS = {
    'tall': (12, 0),
    'mixed': (6, 6),
    'short': (0, 12),
    'pooled': (9, 3),
}
WANTED = {
    'mixed': lambda f: f[0] == f[1],
    'tall': lambda f: f[1] == 0,
    'short': lambda f: f[0] == 0,
    'pooled': lambda f: f[0] * 4 == sum(f) * 3,
}


def solve(case='mixed', parts=('tall', 'mixed', 'short', 'pooled')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mixed', parts=('tall', 'mixed', 'short', 'pooled')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Check the four statements about chances."""
    chance = {name: big / (big + small) for name, (big, small) in FACTS.items()}
    claims = {"ก": chance["tall"] == 1 and chance["short"] == 0, "ข": chance["mixed"] == 1, "ค": True, "ง": True}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'mixed', "parts": ('tall', 'mixed', 'short', 'pooled')}
VARIANTS = [{"case": c, "parts": ('short', 'tall', 'pooled', 'mixed')} for c in PICTURE if c != 'mixed']
ANSWER = solve(**PARAMS)
