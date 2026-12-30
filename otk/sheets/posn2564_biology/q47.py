"""Q47: when the body lacks water the hind pituitary releases more ADH (ข)."""

PICTURE = {
    'dry': 'thirsty',
    'drank': 'drank',
    'deaf': 'deaf',
    'usual': 'usual',
}
# person: (ADH in the blood as dots, urine in mL an hour)
FACTS = {
    'thirsty': (9, 25),
    'usual': (5, 60),
    'drank': (1, 250),
    'deaf': (9, 220),
}
WANTED = {
    'dry': lambda f: f[0] > 5 and f[1] < 60,
    'drank': lambda f: f[0] < 5,
    'deaf': lambda f: f[0] > 5 and f[1] > 60,
    'usual': lambda f: f == (5, 60),
}


def solve(case='dry', parts=('thirsty', 'usual', 'drank', 'deaf')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='dry', parts=('thirsty', 'usual', 'drank', 'deaf')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Compare a normal kidney with much and with little ADH."""
    much, little = FACTS["thirsty"], FACTS["drank"]
    claims = {"ก": much[1] > little[1], "ข": much[0] > FACTS["usual"][0], "ค": little[1] < much[1], "ง": False}      # salt lowers aldosterone
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'dry', "parts": ('thirsty', 'usual', 'drank', 'deaf')}
VARIANTS = [{"case": c, "parts": ('drank', 'thirsty', 'deaf', 'usual')} for c in PICTURE if c != 'dry']
ANSWER = solve(**PARAMS)
