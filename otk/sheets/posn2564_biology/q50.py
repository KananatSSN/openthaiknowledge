"""Q50: ripe sieve tubes and vessels both lack a nucleus and both have a first wall (ก)."""

PICTURE = {
    'sieve': 'sieve',
    'vessel': 'vessel',
    'tracheid': 'tracheid',
    'nucleus': 'plain',
}
# ripe cell: (has a nucleus, has a thick second wall, end wall)
FACTS = {
    'sieve': (False, False, 'sieve plate'),
    'vessel': (False, True, 'open'),
    'tracheid': (False, True, 'pits only'),
    'plain': (True, False, 'closed'),
}
WANTED = {
    'sieve': lambda f: not f[0] and not f[1],
    'vessel': lambda f: f[2] == "open",
    'tracheid': lambda f: "pits" in f[2],
    'nucleus': lambda f: f[0],
}


def solve(case='sieve', parts=('sieve', 'vessel', 'tracheid', 'plain')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sieve', parts=('sieve', 'vessel', 'tracheid', 'plain')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What sieve tubes and vessels share, and the option that lists it."""
    sieve, vessel = FACTS["sieve"], FACTS["vessel"]
    both = {1: not sieve[0] and not vessel[0], 2: True, 3: sieve[2] == vessel[2] == "open", 4: sieve[1] and vessel[1]}
    shared = {n for n, holds in both.items() if holds}
    return [mark for mark, said in {"ก": {1, 2}, "ข": {2, 4}, "ค": {1, 2, 3}, "ง": set()}.items() if said == shared]


PARAMS = {"case": 'sieve', "parts": ('sieve', 'vessel', 'tracheid', 'plain')}
VARIANTS = [{"case": c, "parts": ('tracheid', 'sieve', 'plain', 'vessel')} for c in PICTURE if c != 'sieve']
ANSWER = solve(**PARAMS)
