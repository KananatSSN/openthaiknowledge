"""ข้อ 6 — □5□ × 9□ with partial products 2□5□ and □2□3: the only fit is 357 × 98 (partials 2856 and 3213), product 34986, whose
digits are all different and add to 30.

The answer is A + B + C + D + E. ``solve`` uses the units digits first; ``check`` tries every multiplicand and multiplier."""

PARAMS = {'mid': 5, 'tens': 9}
ANSWER = 30
VARIANTS = [{'mid': 1, 'tens': 3}, {'tens': 3}, {'mid': 1, 'tens': 3}]
NOTE = "Variants change the printed middle digit or the multiplier's tens digit (411 × 35 and 751 × 33 are the only fits)."


def solve(mid=5, tens=9):
    out = set()
    for a in range(1, 10):
        for c in range(10):
            m = 100 * a + 10 * mid + c
            p2 = m * tens
            if not (1000 <= p2 < 10000 and str(p2)[1] == "2" and str(p2)[3] == "3"):
                continue
            for u in range(10):
                p1 = m * u
                if 1000 <= p1 < 10000 and str(p1)[0] == "2" and str(p1)[2] == "5":
                    prod = m * (10 * tens + u)
                    s = str(prod)
                    if len(s) == 5 and len(set(s)) == 5:
                        out.add(sum(int(ch) for ch in s))
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(mid=5, tens=9):
    import re
    out = set()
    for m in range(100, 1000):
        for n in range(10 * tens, 10 * tens + 10):
            p1, p2, prod = m * (n % 10), m * (n // 10), m * n
            if (re.fullmatch(r"\d" + str(mid) + r"\d", str(m)) and re.fullmatch(r"2\d5\d", str(p1)) and re.fullmatch(r"\d2\d3", str(p2))
                    and len(str(prod)) == 5 and len(set(str(prod))) == 5):
                out.add(sum(map(int, str(prod))))
    return out.pop() if len(out) == 1 else tuple(sorted(out))
