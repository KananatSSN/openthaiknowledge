"""Q14: long feathers turn up only in cocks, one in four of them: a sex-limited trait (ก)."""

PICTURE = {
    'cocks': 'limited',
    'swing': 'influenced',
    'hidden': 'plain',
    'strong': 'dominant',
}
# pattern: long feathers of (HH, Hh, hh) cocks, then hens
FACTS = {
    'limited': ((False, False, True), (False, False, False)),
    'influenced': ((False, True, True), (False, False, True)),
    'plain': ((False, False, True), (False, False, True)),
    'dominant': ((True, True, False), (True, True, False)),
}
WANTED = {
    'cocks': lambda f: any(f[0]) and not any(f[1]),
    'swing': lambda f: f[0][1] != f[1][1],
    'hidden': lambda f: f[0] == f[1] and not f[0][1],
    'strong': lambda f: f[0] == f[1] and f[0][1],
}


def solve(case='cocks', parts=('limited', 'influenced', 'plain', 'dominant')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cocks', parts=('limited', 'influenced', 'plain', 'dominant')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Offspring of Hh x Hh in sixteenths under each option's rule, against 12:4 cocks and 16:0 hens."""
    seen = (12, 4, 16, 0)
    share = (4, 8, 4)                                      # HH, Hh, hh of sixteen
    grown = lambda rule: (16 - sum(n for n, long in zip(share, rule[0]) if long), sum(n for n, long in zip(share, rule[0]) if long),
                          16 - sum(n for n, long in zip(share, rule[1]) if long), sum(n for n, long in zip(share, rule[1]) if long))
    options = {"ก": "limited", "ข": "dominant", "ค": "influenced"}
    return [mark for mark, name in options.items() if grown(FACTS[name]) == seen]


PARAMS = {"case": 'cocks', "parts": ('limited', 'influenced', 'plain', 'dominant')}
VARIANTS = [{"case": c, "parts": ('plain', 'limited', 'dominant', 'influenced')} for c in PICTURE if c != 'cocks']
ANSWER = solve(**PARAMS)
