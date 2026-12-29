"""Q97: seaweed and coral compete for light and space (ค)."""

PICTURE = {
    'rivals': 'seaweed',
    'both': 'clownfish',
    'rider': 'remora',
    'eaten': 'starfish',
}
# pair: effect on each partner
FACTS = {
    'seaweed': ('-', '-'),
    'clownfish': ('+', '+'),
    'remora': ('+', '0'),
    'starfish': ('+', '-'),
}
WANTED = {
    'rivals': lambda f: f == ("-", "-"),
    'both': lambda f: f == ("+", "+"),
    'rider': lambda f: f == ("+", "0"),
    'eaten': lambda f: f == ("+", "-"),
}


def solve(case='rivals', parts=('seaweed', 'clownfish', 'remora', 'starfish')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rivals', parts=('seaweed', 'clownfish', 'remora', 'starfish')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'rivals', "parts": ('seaweed', 'clownfish', 'remora', 'starfish')}
VARIANTS = [{"case": c, "parts": ('remora', 'seaweed', 'starfish', 'clownfish')} for c in PICTURE if c != 'rivals']
ANSWER = solve(**PARAMS)
