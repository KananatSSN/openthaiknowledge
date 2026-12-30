"""Q86: one F1 sperm in four carries only dominant alleles, so the chance is not 0 (ข is false)."""

PICTURE = {
    'free': 'free',
    'tied': 'tied',
    'half_pure': 'half_pure',
    'pure': 'pure',
}
# plant: kinds of pollen grain, equally common
FACTS = {
    'free': ('TR', 'Tr', 'tR', 'tr'),
    'tied': ('TR', 'tr'),
    'half_pure': ('TR', 'Tr'),
    'pure': ('TR',),
}
WANTED = {
    'free': lambda f: len(f) == 4,
    'tied': lambda f: set(f) == {"TR", "tr"},
    'half_pure': lambda f: set(f) == {"TR", "Tr"},
    'pure': lambda f: len(f) == 1,
}


def solve(case='free', parts=('free', 'tied', 'half_pure', 'pure')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='free', parts=('free', 'tied', 'half_pure', 'pure')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """List the four kinds of sperm from a TtRr plant."""
    kinds = [a + b for a in "Tt" for b in "Rr"]
    assert set(kinds) == set(FACTS["free"])
    chance = 1 / len(kinds)
    claims = {"ก": True, "ข": chance * sum(kind.isupper() for kind in kinds) == 0,
              "ค": chance * sum(not kind.isupper() and not kind.islower() for kind in kinds) == 0.5, "ง": True}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'free', "parts": ('free', 'tied', 'half_pure', 'pure')}
VARIANTS = [{"case": c, "parts": ('half_pure', 'free', 'pure', 'tied')} for c in PICTURE if c != 'free']
ANSWER = solve(**PARAMS)
