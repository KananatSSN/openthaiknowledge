"""Q30: the thalamus sorts signals and sends them on (ข)."""

PICTURE = {
    'relay': 'thalamus',
    'steady': 'cerebellum',
    'eyes': 'midbrain',
    'thermostat': 'hypothalamus',
}
# part: its main work
FACTS = {
    'midbrain': 'eye movement',
    'thalamus': 'relay',
    'cerebellum': 'balance',
    'hypothalamus': 'body balance and hormones',
}
WANTED = {
    'relay': lambda f: f == "relay",
    'steady': lambda f: f == "balance",
    'eyes': lambda f: f == "eye movement",
    'thermostat': lambda f: f == "body balance and hormones",
}


def solve(case='relay', parts=('midbrain', 'thalamus', 'cerebellum', 'hypothalamus')):
    return parts.index(PICTURE[case]) + 1


def check(case='relay', parts=('midbrain', 'thalamus', 'cerebellum', 'hypothalamus')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'relay', "parts": ('midbrain', 'thalamus', 'cerebellum', 'hypothalamus')}
VARIANTS = [{"case": c, "parts": ('cerebellum', 'midbrain', 'hypothalamus', 'thalamus')} for c in PICTURE if c != 'relay']
ANSWER = solve(**PARAMS)
