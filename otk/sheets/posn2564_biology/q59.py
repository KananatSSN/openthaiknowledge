"""Q59: warming does not touch all plants alike (ก)."""

PICTURE = {
    'cool': 'cool',
    'hot': 'hot',
    'mild': 'mild',
    'warm': 'warm',
}
# plant: temperature in degrees Celsius at which it makes sugar fastest
FACTS = {
    'cool': 15,
    'mild': 25,
    'warm': 35,
    'hot': 43,
}
WANTED = {
    'cool': lambda f: f == min(FACTS.values()),
    'hot': lambda f: f == max(FACTS.values()),
    'mild': lambda f: 20 <= f <= 30,
    'warm': lambda f: 30 < f < 40,
}


def solve(case='cool', parts=('cool', 'mild', 'warm', 'hot')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cool', parts=('cool', 'mild', 'warm', 'hot')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Warm every plant by five degrees from 25 and see which gain."""
    gains = {name: abs(best - 30) < abs(best - 25) for name, best in FACTS.items()}
    claims = {"ก": len(set(gains.values())) > 1, "ข": all(gains.values()), "ค": False, "ง": False}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'cool', "parts": ('cool', 'mild', 'warm', 'hot')}
VARIANTS = [{"case": c, "parts": ('warm', 'cool', 'hot', 'mild')} for c in PICTURE if c != 'cool']
ANSWER = solve(**PARAMS)
