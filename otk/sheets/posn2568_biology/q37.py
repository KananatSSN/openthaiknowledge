"""Q37: pollen forms by mitosis of the microspore (1) and the megaspore mother cell gives 4 megaspores by meiosis (4), so ข."""

PICTURE = {
    'halve': 'four_spores',
    'grain': 'pollen_mitosis',
    'sperm': 'sperm_mitosis',
    'sac': 'sac_mitoses',
}
# arrow: (kind of division, where, nuclei at the end)
FACTS = {
    'four_spores': ('meiosis', 'anther', 4),
    'pollen_mitosis': ('mitosis', 'anther', 2),
    'sperm_mitosis': ('mitosis', 'anther', 3),
    'sac_mitoses': ('mitosis', 'ovule', 8),
}
WANTED = {
    'halve': lambda f: f[0] == "meiosis",
    'grain': lambda f: f[2] == 2,
    'sperm': lambda f: f[2] == 3,
    'sac': lambda f: f[1] == "ovule",
}


def solve(case='halve', parts=('four_spores', 'pollen_mitosis', 'sperm_mitosis', 'sac_mitoses')):
    return parts.index(PICTURE[case]) + 1


def check(case='halve', parts=('four_spores', 'pollen_mitosis', 'sperm_mitosis', 'sac_mitoses')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'halve', "parts": ('four_spores', 'pollen_mitosis', 'sperm_mitosis', 'sac_mitoses')}
VARIANTS = [{"case": c, "parts": ('sperm_mitosis', 'four_spores', 'sac_mitoses', 'pollen_mitosis')} for c in PICTURE if c != 'halve']
ANSWER = solve(**PARAMS)
