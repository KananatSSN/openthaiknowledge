"""ข้อ 2 — 24 + 22 + 21 = 67 = 21 + 2t + 3·4 gives t = 17 who like exactly two; the class has 42, and 42 − 24 = 18.

``check`` fills the regions of the diagram in every way that fits."""
PARAMS = {'maths': 24, 'english': 22, 'thai': 21, 'one': 21, 'three': 4}
ANSWER = 18
VARIANTS = [{'one': 27}, {'three': 2}, {'maths': 20, 'one': 22, 'three': 5}]


def solve(maths, english, thai, one, three):
    two = (maths + english + thai - one - 3 * three) // 2
    return one + two + three - maths


def check(maths, english, thai, one, three):
    seen = set()
    for me in range(maths + 1):
        for mt in range(maths - me - three + 1):
            for et in range(min(english - me, thai - mt) - three + 1):
                m, e, t = maths - me - mt - three, english - me - et - three, thai - mt - et - three
                if min(m, e, t) >= 0 and m + e + t == one:
                    seen.add(e + t + et)
    return seen.pop() if len(seen) == 1 else None
