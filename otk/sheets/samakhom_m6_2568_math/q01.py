"""ข้อ 1 — n(A ∪ D) + n(B ∪ C) = n(A) + n(B) + n(C ∪ D) = 100 + n(A ∩ B) + 3, so n(A ∩ B) = 112 − 103 = 9.

``ad``, ``bc``, ``ab`` and ``cd`` are the four numbers. ``check`` tries all sizes of the parts."""
PARAMS = {'ad': 45, 'bc': 67, 'ab': 100, 'cd': 3}
ANSWER = 9
VARIANTS = [{'ad': 50}, {'cd': 5}, {'ad': 20, 'bc': 25, 'ab': 30, 'cd': 4}]


def solve(ad, bc, ab, cd):
    return ad + bc - ab - cd


def check(ad, bc, ab, cd):
    out = set()
    for c in range(cd + 1):
        d = cd - c
        for both in range(ab + 1):
            only_a = ad - d - both
            only_b = ab - both - only_a
            if only_a >= c and only_b >= d and only_b + both + c == bc:
                out.add(both)
    return out.pop() if len(out) == 1 else None
