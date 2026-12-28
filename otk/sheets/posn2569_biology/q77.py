"""Q77: antiserum against snake venom is immunoglobulin, which plasma cells make (ก). Neutrophils do not clear pollen from
alveoli, B cells do not make histamine, and helper T cells do not work with basophils on bacteria."""

PICTURE = {
    'serum': 'antiserum',
    'booster': 'two_vaccines',
    'one dose': 'one_vaccine',
    'control': 'salt_water',
}
# curve: (ready-made antibody given?, doses of vaccine)
FACTS = {
    'one_vaccine': (False, 1),
    'two_vaccines': (False, 2),
    'antiserum': (True, 0),
    'salt_water': (False, 0),
}
WANTED = {
    'serum': lambda f: f[0],
    'booster': lambda f: f[1] == 2,
    'one dose': lambda f: f[1] == 1,
    'control': lambda f: f == (False, 0),
}


def solve(case='serum', parts=('one_vaccine', 'two_vaccines', 'antiserum', 'salt_water')):
    return parts.index(PICTURE[case]) + 1


def check(case='serum', parts=('one_vaccine', 'two_vaccines', 'antiserum', 'salt_water')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'serum', "parts": ('one_vaccine', 'two_vaccines', 'antiserum', 'salt_water')}
VARIANTS = [{"case": c, "parts": ('antiserum', 'one_vaccine', 'salt_water', 'two_vaccines')} for c in PICTURE if c != 'serum']
ANSWER = solve(**PARAMS)
