"""Q61: while a plant transports, phloem is under positive pressure and xylem under negative pressure (ง)."""

PICTURE = {
    'pull': 'xylem_noon',
    'source': 'phloem_leaf',
    'sink': 'phloem_root',
    'push': 'xylem_night',
}
# tube: (tissue, pressure in megapascals)
FACTS = {
    'phloem_leaf': ('phloem', 1.4),
    'phloem_root': ('phloem', 0.6),
    'xylem_noon': ('xylem', -1.2),
    'xylem_night': ('xylem', 0.1),
}
WANTED = {
    'pull': lambda f: f[1] < 0,
    'source': lambda f: f[1] > 1,
    'sink': lambda f: f[0] == "phloem" and f[1] < 1,
    'push': lambda f: f[0] == "xylem" and f[1] > 0,
}


def solve(case='pull', parts=('phloem_leaf', 'phloem_root', 'xylem_noon', 'xylem_night')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pull', parts=('phloem_leaf', 'phloem_root', 'xylem_noon', 'xylem_night')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pull', "parts": ('phloem_leaf', 'phloem_root', 'xylem_noon', 'xylem_night')}
VARIANTS = [{"case": c, "parts": ('xylem_noon', 'phloem_leaf', 'xylem_night', 'phloem_root')} for c in PICTURE if c != 'pull']
ANSWER = solve(**PARAMS)
