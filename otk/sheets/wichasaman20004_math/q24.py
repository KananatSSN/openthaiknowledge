"""ข้อ 24 — 89 pupils study something; 66 boys take both subjects and 22 girls take mathematics only, leaving exactly one more pupil.
If a girl takes English, she is that pupil, so the boys taking mathematics are exactly the 66 (option 2). Every other
option fails for some placement of the last pupil.

The answer is the option that holds in every case. ``solve`` reasons about the single remaining pupil;
``check`` enumerates every filling of the six (boy/girl × maths only/English only/both) cells."""

from itertools import product

PARAMS = {'total': 100, 'none': 11, 'boys_both': 66, 'girls_m_only': 22}
ANSWER = 2
VARIANTS = [{'total': 80, 'none': 9, 'boys_both': 50, 'girls_m_only': 20},
            {'total': 60, 'none': 5, 'boys_both': 30, 'girls_m_only': 24},
            {'total': 120, 'none': 20, 'boys_both': 70, 'girls_m_only': 29}]


def _statements(cells, boys_both, girls_m_only):
    bm, be, bb, gm, ge, gb = cells
    boys_math = bm + bb
    girls_eng = ge + gb
    eng = be + bb + ge + gb
    math_ = bm + bb + gm + gb
    return {1: girls_eng > 0 or boys_math == boys_both + 1,
            2: girls_eng == 0 or boys_math == boys_both,
            3: boys_math != boys_both + 1 or girls_eng > 0,
            4: eng == boys_both + 1,
            5: math_ == boys_both + girls_m_only}


def solve(total=100, none=11, boys_both=66, girls_m_only=22):
    rest = total - none - boys_both - girls_m_only
    assert rest == 1
    # the last pupil is a boy (maths only / English only) or a girl (English only / both)
    cases = [(1, 0, 0, 0, 0, 0), (0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0), (0, 0, 0, 0, 0, 1)]
    cases = [(bm, be, boys_both, girls_m_only, ge, gb) for bm, be, _, _, ge, gb in cases]
    good = [k for k in range(1, 6) if all(_statements(c, boys_both, girls_m_only)[k] for c in cases)]
    return good[0] if len(good) == 1 else None


def check(total=100, none=11, boys_both=66, girls_m_only=22):
    rest = total - none - boys_both - girls_m_only
    cases = [(bm, be, boys_both, girls_m_only, ge, gb)
             for bm, be, ge, gb in product(range(rest + 1), repeat=4) if bm + be + ge + gb == rest]
    good = [k for k in range(1, 6) if all(_statements(c, boys_both, girls_m_only)[k] for c in cases)]
    return good[0] if len(good) == 1 else None
