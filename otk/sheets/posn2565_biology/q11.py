"""Q11: both reciprocal crosses agree, yet black is 3 of 4 in males and 1 of 4 in females: sex changes how the gene shows (ค)."""

PICTURE = {
    'influenced': 'sex_changes_it',
    'plain': 'same_in_both',
    'x': 'on_the_x',
    'limited': 'males_only',
}
# trait: (black males, yellow males, black females, yellow females) of sixteen
FACTS = {
    'sex_changes_it': (6, 2, 2, 6),
    'same_in_both': (6, 2, 6, 2),
    'on_the_x': (4, 4, 8, 0),
    'males_only': (6, 2, 0, 8),
}
WANTED = {
    'influenced': lambda f: f[0] == 3 * f[1] and f[3] == 3 * f[2],
    'plain': lambda f: f[:2] == f[2:],
    'x': lambda f: f[0] == f[1] and f[3] == 0,
    'limited': lambda f: f[0] and f[2] == 0,
}


def solve(case='influenced', parts=('sex_changes_it', 'same_in_both', 'on_the_x', 'males_only')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='influenced', parts=('sex_changes_it', 'same_in_both', 'on_the_x', 'males_only')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Fit each option's rule to the counts of both reciprocal crosses."""
    crosses = ((749, 263, 241, 736), (751, 258, 247, 746))
    near = lambda part, other, share: abs(part / (part + other) - share) < 0.03
    if all(near(black_m, yellow_m, 0.75) and near(black_f, yellow_f, 0.25)
           for black_m, black_f, yellow_m, yellow_f in crosses):
        return ["ค"]
    return []


PARAMS = {"case": 'influenced', "parts": ('sex_changes_it', 'same_in_both', 'on_the_x', 'males_only')}
VARIANTS = [{"case": c, "parts": ('on_the_x', 'sex_changes_it', 'males_only', 'same_in_both')} for c in PICTURE if c != 'influenced']
ANSWER = solve(**PARAMS)
