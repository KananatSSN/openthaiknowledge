"""Q56: without ferredoxin-NADP+ reductase no NADPH is made, but electrons cycling round photosystem I still give some
ATP (ง)."""

PICTURE = {
    'no reductase': 'no_reductase',
    'healthy': 'healthy',
    'no synthase': 'no_atp_synthase',
    'dark': 'kept_dark',
}
# chloroplast: (light?, reductase works?, ATP synthase works?)
FACTS = {
    'healthy': (True, True, True),
    'no_reductase': (True, False, True),
    'no_atp_synthase': (True, True, False),
    'kept_dark': (False, True, True),
}
WANTED = {
    'no reductase': lambda f: f[0] and not f[1],
    'healthy': lambda f: all(f),
    'no synthase': lambda f: f[0] and not f[2],
    'dark': lambda f: not f[0],
}


def solve(case='no reductase', parts=('healthy', 'no_reductase', 'no_atp_synthase', 'kept_dark')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='no reductase', parts=('healthy', 'no_reductase', 'no_atp_synthase', 'kept_dark')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'no reductase', "parts": ('healthy', 'no_reductase', 'no_atp_synthase', 'kept_dark')}
VARIANTS = [{"case": c, "parts": ('no_atp_synthase', 'healthy', 'kept_dark', 'no_reductase')} for c in PICTURE if c != 'no reductase']
ANSWER = solve(**PARAMS)
