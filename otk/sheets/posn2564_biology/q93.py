"""Q93: I is skeletal muscle, II its tendon and III the bone (ข)."""

PICTURE = {
    'tendon': 'tendon',
    'fibre': 'fibre',
    'bundle': 'bundle',
    'bone': 'bone',
}
# part: what it is
FACTS = {
    'fibre': 'one long muscle cell',
    'bundle': 'many cells wrapped together',
    'tendon': 'tough cord from muscle to bone',
    'bone': 'hard part that is pulled',
}
WANTED = {
    'tendon': lambda f: "cord" in f,
    'fibre': lambda f: "one long" in f,
    'bundle': lambda f: "many" in f,
    'bone': lambda f: "hard" in f,
}


def solve(case='tendon', parts=('fibre', 'bundle', 'tendon', 'bone')):
    return parts.index(PICTURE[case]) + 1


def check(case='tendon', parts=('fibre', 'bundle', 'tendon', 'bone')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Name the three drawn parts in order."""
    pulls_a_bone = "bone" in FACTS["tendon"]
    drawn = ("skeletal muscle" if pulls_a_bone else "smooth muscle", "tendon", "bone")
    rows = {"ก": ("smooth muscle", "tendon", "bone"), "ข": ("skeletal muscle", "tendon", "bone"), "ค": ("smooth muscle", "bone", "tendon"), "ง": ("skeletal muscle", "bone", "tendon")}
    return [mark for mark, row in rows.items() if row == drawn]


PARAMS = {"case": 'tendon', "parts": ('fibre', 'bundle', 'tendon', 'bone')}
VARIANTS = [{"case": c, "parts": ('tendon', 'fibre', 'bone', 'bundle')} for c in PICTURE if c != 'tendon']
ANSWER = solve(**PARAMS)
