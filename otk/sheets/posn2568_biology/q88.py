"""Q88: every gymnosperm is a seed plant, not only some (ง is wrong)."""

PICTURE = {
    'woody': 'ovule_scale',
    'anther': 'stamen',
    'fruit': 'carpel',
    'sacs': 'pollen_scale',
}
# part: (plant group, bears)
FACTS = {
    'ovule_scale': ('gymnosperm', 'ovules'),
    'pollen_scale': ('gymnosperm', 'pollen'),
    'stamen': ('angiosperm', 'pollen'),
    'carpel': ('angiosperm', 'ovules'),
}
WANTED = {
    'woody': lambda f: f == ("gymnosperm", "ovules"),
    'anther': lambda f: f == ("angiosperm", "pollen"),
    'fruit': lambda f: f == ("angiosperm", "ovules"),
    'sacs': lambda f: f == ("gymnosperm", "pollen"),
}


def solve(case='woody', parts=('ovule_scale', 'pollen_scale', 'stamen', 'carpel')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='woody', parts=('ovule_scale', 'pollen_scale', 'stamen', 'carpel')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'woody', "parts": ('ovule_scale', 'pollen_scale', 'stamen', 'carpel')}
VARIANTS = [{"case": c, "parts": ('stamen', 'ovule_scale', 'carpel', 'pollen_scale')} for c in PICTURE if c != 'woody']
ANSWER = solve(**PARAMS)
