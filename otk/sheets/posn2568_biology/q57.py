"""Q57: sight, smell and taste of food reach the brain by sensory nerves, not the parasympathetic system (ก is wrong)."""

PICTURE = {
    'nerve': 'saliva_gland',
    'wave': 'gullet',
    'ring': 'sphincter',
    'acid': 'stomach',
}
# part: what it does
FACTS = {
    'saliva_gland': 'secretes',
    'gullet': 'pushes',
    'sphincter': 'closes',
    'stomach': 'churns',
}
WANTED = {
    'nerve': lambda f: f == "secretes",
    'wave': lambda f: f == "pushes",
    'ring': lambda f: f == "closes",
    'acid': lambda f: f == "churns",
}


def solve(case='nerve', parts=('saliva_gland', 'gullet', 'sphincter', 'stomach')):
    return parts.index(PICTURE[case]) + 1


def check(case='nerve', parts=('saliva_gland', 'gullet', 'sphincter', 'stomach')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'nerve', "parts": ('saliva_gland', 'gullet', 'sphincter', 'stomach')}
VARIANTS = [{"case": c, "parts": ('sphincter', 'saliva_gland', 'stomach', 'gullet')} for c in PICTURE if c != 'nerve']
ANSWER = solve(**PARAMS)
