"""Q47: auxin gathers on the shaded side, whose cells grow longer (ข)."""

PICTURE = {
    'bend': 'side_light',
    'no_source': 'tip_cut',
    'no_signal': 'tip_capped',
    'even': 'top_light',
}
# seedling: (tip present, tip lit from one side)
FACTS = {
    'side_light': ('tip', 'side'),
    'tip_cut': ('none', 'side'),
    'tip_capped': ('tip', 'dark'),
    'top_light': ('tip', 'top'),
}
WANTED = {
    'bend': lambda f: f == ("tip", "side"),
    'no_source': lambda f: f[0] == "none",
    'no_signal': lambda f: f[1] == "dark",
    'even': lambda f: f[1] == "top",
}


def solve(case='bend', parts=('side_light', 'tip_cut', 'tip_capped', 'top_light')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bend', parts=('side_light', 'tip_cut', 'tip_capped', 'top_light')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'bend', "parts": ('side_light', 'tip_cut', 'tip_capped', 'top_light')}
VARIANTS = [{"case": c, "parts": ('tip_capped', 'side_light', 'top_light', 'tip_cut')} for c in PICTURE if c != 'bend']
ANSWER = solve(**PARAMS)
