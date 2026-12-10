"""ข้อ 33 — the labels repeat every 4 figures (figure 5 matches figure 1); 2025 ≡ 1 (mod 4), and of the choices only 993 ≡ 1: option 5.

The answer is the option. ``solve`` finds the period from the listed figures and compares residues; ``check`` extends the list to
each choice and compares labels."""

PARAMS = {'figs': ('ACB', 'BAC', 'CAB', 'BCA', 'ACB', 'BAC'), 'ask': 2025, 'opts': (2568, 1323, 3234, 4554, 993)}
ANSWER = 5
VARIANTS = [{'ask': 2024}, {'ask': 2026}, {'opts': (5, 6, 7, 8, 9)}]


def solve(figs=('ACB', 'BAC', 'CAB', 'BCA', 'ACB', 'BAC'), ask=2025, opts=(2568, 1323, 3234, 4554, 993)):
    p = next(p for p in range(1, len(figs)) if all(figs[i] == figs[i + p] for i in range(len(figs) - p)))
    good = [i + 1 for i, o in enumerate(opts) if o % p == ask % p]
    return good[0] if len(good) == 1 else tuple(good)


def check(figs=('ACB', 'BAC', 'CAB', 'BCA', 'ACB', 'BAC'), ask=2025, opts=(2568, 1323, 3234, 4554, 993)):
    p = next(p for p in range(1, len(figs)) if figs[p] == figs[0] and figs[p + 1] == figs[1])
    seq = [figs[i % p] for i in range(max(opts + (ask,)))]
    good = [i + 1 for i, o in enumerate(opts) if seq[o - 1] == seq[ask - 1]]
    return good[0] if len(good) == 1 else tuple(good)
