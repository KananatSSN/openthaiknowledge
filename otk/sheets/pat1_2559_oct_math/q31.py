"""ข้อ 31 — A − B, B − C, C − A and A ∩ B ∩ C split the union, so the last has 70 − 7 − 25 − 18 − 16 = 4 members.

``check`` fills the regions in every way that fits."""
PARAMS = {'total': 70, 'a_b': 25, 'b_c': 18, 'c_a': 16, 'none': 7}
ANSWER = 4
VARIANTS = [{'total': 80}, {'none': 2}, {'a_b': 10, 'b_c': 9, 'c_a': 8, 'total': 40}]


def solve(total, a_b, b_c, c_a, none):
    return total - none - a_b - b_c - c_a


def check(total, a_b, b_c, c_a, none):
    seen = set()
    for ac in range(a_b + 1):
        for ab in range(b_c + 1):
            for bc in range(c_a + 1):
                only = (a_b - ac) + (b_c - ab) + (c_a - bc)
                seen.add(total - none - only - ab - bc - ac)
    return seen.pop() if len(seen) == 1 else None
