"""Q1: the walled cell is a plant's, which has plastids too, so more kinds of double-membraned organelle (ข)."""

PICTURE = {
    'walled': 'plant_anaphase',
    'asters': 'animal_anaphase',
    'plate': 'plate',
    'pinch': 'furrow',
}
# cell: (kind, stage)
FACTS = {
    'plant_anaphase': ('plant', 'anaphase'),
    'animal_anaphase': ('animal', 'anaphase'),
    'plate': ('plant', 'cytokinesis'),
    'furrow': ('animal', 'cytokinesis'),
}
WANTED = {
    'walled': lambda f: f == ("plant", "anaphase"),
    'asters': lambda f: f == ("animal", "anaphase"),
    'plate': lambda f: f == ("plant", "cytokinesis"),
    'pinch': lambda f: f == ("animal", "cytokinesis"),
}


def solve(case='walled', parts=('plant_anaphase', 'animal_anaphase', 'plate', 'furrow')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='walled', parts=('plant_anaphase', 'animal_anaphase', 'plate', 'furrow')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'walled', "parts": ('plant_anaphase', 'animal_anaphase', 'plate', 'furrow')}
VARIANTS = [{"case": c, "parts": ('plate', 'plant_anaphase', 'furrow', 'animal_anaphase')} for c in PICTURE if c != 'walled']
ANSWER = solve(**PARAMS)
