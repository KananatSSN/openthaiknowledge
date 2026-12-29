"""Q55: paraquat takes the electrons meant for ferredoxin, so less NADPH is made and the Calvin cycle slows (ก). It acts
after photosystem I, and ferredoxin is on the stroma side."""

PICTURE = {
    'paraquat': 'photosystem_1',
    'water': 'photosystem_2',
    'pump': 'cytochrome',
    'atp': 'atp_synthase',
}
# complex: (place in the electron chain, uses light?, what it does)
FACTS = {
    'photosystem_2': (1, True, 'splits water'),
    'cytochrome': (2, False, 'pumps H+ into the lumen'),
    'photosystem_1': (3, True, 'reduces ferredoxin'),
    'atp_synthase': (None, False, 'makes ATP'),
}
WANTED = {
    'paraquat': lambda f: f[2] == "reduces ferredoxin",
    'water': lambda f: f[2] == "splits water",
    'pump': lambda f: "pumps" in f[2],
    'atp': lambda f: f[0] is None,
}


def solve(case='paraquat', parts=('photosystem_2', 'cytochrome', 'photosystem_1', 'atp_synthase')):
    return parts.index(PICTURE[case]) + 1


def check(case='paraquat', parts=('photosystem_2', 'cytochrome', 'photosystem_1', 'atp_synthase')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'paraquat', "parts": ('photosystem_2', 'cytochrome', 'photosystem_1', 'atp_synthase')}
VARIANTS = [{"case": c, "parts": ('photosystem_1', 'photosystem_2', 'atp_synthase', 'cytochrome')} for c in PICTURE if c != 'paraquat']
ANSWER = solve(**PARAMS)
