"""Q37: which statement on the evidence for evolution is wrong? That a human arm and a butterfly's wing share
an origin (ข): one is a vertebrate forelimb with bones, the other a sheet of cuticle."""

PICTURE = {
    'neither': 'arm_butterfly',
    'homologous': 'arm_bat',
    'analogous': 'bird_butterfly',
    'both': 'arm_ape',
}
# pair: (first is a vertebrate forelimb?, second is one too?, job of the first, job of the second)
FACTS = {
    'arm_ape': (True, True, 'grasp', 'grasp'),
    'arm_bat': (True, True, 'grasp', 'fly'),
    'bird_butterfly': (True, False, 'fly', 'fly'),
    'arm_butterfly': (True, False, 'grasp', 'fly'),
}
WANTED = {
    'neither': lambda f: f[0] != f[1] and f[2] != f[3],
    'homologous': lambda f: f[0] == f[1] and f[2] != f[3],
    'analogous': lambda f: f[0] != f[1] and f[2] == f[3],
    'both': lambda f: f[0] == f[1] and f[2] == f[3],
}


def solve(case='neither', parts=('arm_ape', 'arm_bat', 'bird_butterfly', 'arm_butterfly')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='neither', parts=('arm_ape', 'arm_bat', 'bird_butterfly', 'arm_butterfly')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'neither', "parts": ('arm_ape', 'arm_bat', 'bird_butterfly', 'arm_butterfly')}
VARIANTS = [{"case": c, "parts": ('bird_butterfly', 'arm_ape', 'arm_butterfly', 'arm_bat')} for c in PICTURE if c != 'neither']
ANSWER = solve(**PARAMS)
