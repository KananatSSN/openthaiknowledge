"""Q6: breathing is slower at 15 than at 45 degrees, so more oxygen is left (ง)."""

PICTURE = {
    'fast': 'warm',
    'slow': 'cold',
    'twice': 'room',
    'over': 'hot',
}
# tube: (temperature, minutes until the dye changed)
FACTS = {
    'cold': (5, 36),
    'room': (25, 18),
    'warm': (45, 4),
    'hot': (60, 14),
}
WANTED = {
    'fast': lambda f: f[1] == min(t for _, t in FACTS.values()),
    'slow': lambda f: f[1] == max(t for _, t in FACTS.values()),
    'twice': lambda f: 2 * f[1] == max(t for _, t in FACTS.values()),
    'over': lambda f: f[0] == max(d for d, _ in FACTS.values()),
}


def solve(case='fast', parts=('cold', 'room', 'warm', 'hot')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fast', parts=('cold', 'room', 'warm', 'hot')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Breathing rate is one over the paper's time; the tubes are compared after equal time."""
    minutes = {0: 35, 15: 19, 28: 16, 45: 4, 60: 14}
    rate = {warm: 1 / t for warm, t in minutes.items()}
    oxygen_left = {warm: 1 - 4 * r for warm, r in rate.items()}
    claims = {"ก": rate[0] == 0, "ข": False, "ค": rate[28] > rate[60], "ง": oxygen_left[15] > oxygen_left[45]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'fast', "parts": ('cold', 'room', 'warm', 'hot')}
VARIANTS = [{"case": c, "parts": ('warm', 'cold', 'hot', 'room')} for c in PICTURE if c != 'fast']
ANSWER = solve(**PARAMS)
