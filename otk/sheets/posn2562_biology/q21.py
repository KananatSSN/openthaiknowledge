"""Q21: the heart can beat by itself, set off by its sinoatrial node (ข)."""

PICTURE = {
    'lost': 'lost',
    'excited': 'excited',
    'blocked': 'blocked',
    'calm': 'calm',
}
# trace: (small first waves, tall beats) in the same six seconds
FACTS = {
    'calm': (6, 6),
    'excited': (10, 10),
    'lost': (0, 3),
    'blocked': (6, 4),
}
WANTED = {
    'lost': lambda f: f[0] == 0,
    'excited': lambda f: f[1] > 8,
    'blocked': lambda f: f[0] > f[1],
    'calm': lambda f: f[0] == f[1] < 8,
}


def solve(case='lost', parts=('calm', 'excited', 'lost', 'blocked')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='lost', parts=('calm', 'excited', 'lost', 'blocked')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims on how the human heart works."""
    rate = {name: 10 * tall for name, (_, tall) in FACTS.items()}      # beats in a minute
    output = lambda per_minute, stroke: per_minute * stroke
    claims = {"ก": rate["excited"] == rate["calm"], "ข": FACTS["calm"][0] == FACTS["calm"][1] > 0,
              "ค": False,                                   # the trace is electrical, not the squeeze itself
              "ง": output(70, 80) < output(70, 60)}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'lost', "parts": ('calm', 'excited', 'lost', 'blocked')}
VARIANTS = [{"case": c, "parts": ('lost', 'calm', 'blocked', 'excited')} for c in PICTURE if c != 'lost']
ANSWER = solve(**PARAMS)
