"""Q40: 64 % of the plants make the toxin (T_). In Hardy-Weinberg balance q = 0.6, p = 0.40, and 48 % are Tt (ก)."""

#: Percent of plants that are (TT, Tt, tt).
GENOTYPES = {"p_04": (16, 48, 36), "p_06": (36, 48, 16), "p_02": (4, 32, 64), "unbalanced": (40, 24, 36)}
PICTURE = {"64 % toxic": "p_04", "84 % toxic": "p_06", "p is 0.2": "p_02", "out of balance": "unbalanced"}


def solve(case='64 % toxic', parts=('p_04', 'p_06', 'p_02', 'unbalanced')):
    return "ABCD"[parts.index(PICTURE[case])]


def balance(p):
    """Percent of TT, Tt and tt for the frequency ``p`` of T, in tenths, from every pair of ten gametes."""
    gametes = "T" * p + "t" * (10 - p)
    pairs = ["".join(sorted(a + b)) for a in gametes for b in gametes]
    return tuple(pairs.count(kind) for kind in ("TT", "Tt", "tt"))


def check(case="64 % toxic", parts=('p_04', 'p_06', 'p_02', 'unbalanced')):
    in_balance = {part: GENOTYPES[part] in [balance(p) for p in range(11)] for part in parts}
    wanted = {"64 % toxic": lambda g, ok: ok and g[0] + g[1] == 64, "84 % toxic": lambda g, ok: ok and g[0] + g[1] == 84,
              "p is 0.2": lambda g, ok: ok and 2 * g[0] + g[1] == 40, "out of balance": lambda g, ok: not ok}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(GENOTYPES[part], in_balance[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": '64 % toxic', "parts": ('p_04', 'p_06', 'p_02', 'unbalanced')}
VARIANTS = [{"case": c, "parts": ('p_02', 'p_04', 'unbalanced', 'p_06')} for c in PICTURE if c != '64 % toxic']
ANSWER = solve(**PARAMS)
