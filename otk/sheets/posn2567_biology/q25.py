"""Q25: auxin and gibberellin both lengthen the stem; they do not oppose each other (ข is wrong)."""

PICTURE = {
    'tall': 'stretching',
    'bushy': 'branching',
    'grain': 'sprouting',
    'autumn': 'ageing',
}
# pair: (process, first hormone helps, second hormone helps)
FACTS = {
    'branching': ('branching', False, True),
    'stretching': ('stem growth', True, True),
    'sprouting': ('germination', True, False),
    'ageing': ('leaf fall', True, True),
}
WANTED = {
    'tall': lambda f: f == ("stem growth", True, True),
    'bushy': lambda f: f[1:] == (False, True),
    'grain': lambda f: f[1:] == (True, False),
    'autumn': lambda f: f[0] == "leaf fall",
}


def solve(case='tall', parts=('branching', 'stretching', 'sprouting', 'ageing')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='tall', parts=('branching', 'stretching', 'sprouting', 'ageing')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'tall', "parts": ('branching', 'stretching', 'sprouting', 'ageing')}
VARIANTS = [{"case": c, "parts": ('sprouting', 'branching', 'ageing', 'stretching')} for c in PICTURE if c != 'tall']
ANSWER = solve(**PARAMS)
