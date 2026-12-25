"""ข้อ 29 — the three counts add to 37 at least, and an order fits one or two of them; with each order chosen, 17 fit two and 3 fit one.
R first: S-before-M 7 and M-before-S 1, together 8.

``n`` = 20 voters; ``mr``, ``sm`` and ``rs`` are 11, 12 and 14. ``check`` tries all numbers of votes."""
PARAMS = {'n': 20, 'mr': 11, 'sm': 12, 'rs': 14}
ANSWER = 8
VARIANTS = [{'n': 10, 'mr': 5, 'sm': 6, 'rs': 6}, {'n': 12, 'mr': 7, 'sm': 7, 'rs': 7}, {'n': 15, 'mr': 9, 'sm': 10, 'rs': 8}]


def solve(n, mr, sm, rs):
    assert mr + sm + rs == 2 * n - 3                      # the largest possible, so the "at least" is exact
    return 1 + ((sm - 1) + (rs - 1) - (mr - 1)) // 2


def check(n, mr, sm, rs):
    out = set()
    for MRS in range(1, mr):
        for MSR in range(1, mr - MRS):
            SMR = mr - MRS - MSR
            for RSM in range(1, sm - SMR):
                SRM = sm - SMR - RSM
                RMS = n - MRS - MSR - SMR - RSM - SRM
                if RMS >= 1 and RMS + RSM + MRS >= rs:
                    out.add(RMS + RSM)
    return out.pop() if len(out) == 1 else None
