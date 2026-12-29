"""Q53: chloroplasts in the light with NADP+, ADP and Pi but no CO2: NADPH is made and not oxidised (ก), because the
Calvin cycle cannot run."""

PICTURE = {
    'no co2': 'light_no_co2',
    'co2': 'light_with_co2',
    'dark': 'always_dark',
    'light off': 'dark_again',
}
# curve: (light from minute 1, CO2 present, minute the light goes off)
FACTS = {
    'light_no_co2': (True, False, None),
    'light_with_co2': (True, True, None),
    'always_dark': (False, True, None),
    'dark_again': (True, True, 4),
}
WANTED = {
    'no co2': lambda f: f[0] and not f[1],
    'co2': lambda f: f[0] and f[1] and f[2] is None,
    'dark': lambda f: not f[0],
    'light off': lambda f: f[2] == 4,
}


def solve(case='no co2', parts=('light_no_co2', 'light_with_co2', 'always_dark', 'dark_again')):
    return parts.index(PICTURE[case]) + 1


def check(case='no co2', parts=('light_no_co2', 'light_with_co2', 'always_dark', 'dark_again')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'no co2', "parts": ('light_no_co2', 'light_with_co2', 'always_dark', 'dark_again')}
VARIANTS = [{"case": c, "parts": ('always_dark', 'light_no_co2', 'dark_again', 'light_with_co2')} for c in PICTURE if c != 'no co2']
ANSWER = solve(**PARAMS)
