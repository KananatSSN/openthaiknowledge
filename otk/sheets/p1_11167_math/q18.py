"""ข้อ 18 — numbers round a circle can be joined in pairs without crossings only if the pairs nest; 1, 3, 2, 2, 3, 1 nests (option 2), the other two cross.

Each option lists the numbers clockwise. The answer is the 1-based option whose equal numbers can be joined inside the circle without crossings. ``solve`` uses a stack (pairs must nest); ``check`` tests every two chords for interleaving."""

PARAMS = {'opts': [[1, 2, 3, 3, 1, 2], [1, 3, 2, 2, 3, 1], [1, 2, 3, 2, 1, 3]]}
ANSWER = 2
VARIANTS = [{'opts': [[1, 3, 2, 2, 3, 1], [1, 2, 3, 3, 1, 2], [1, 2, 3, 2, 1, 3]]}, {'opts': [[1, 2, 3, 3, 1, 2], [1, 3, 2, 3, 2, 1], [1, 1, 2, 3, 3, 2]]}, {'opts': [[1, 2, 1, 2], [1, 2, 2, 1, 3, 3], [3, 1, 2, 3, 1, 2]]}]


def solve(opts=[[1, 2, 3, 3, 1, 2], [1, 3, 2, 2, 3, 1], [1, 2, 3, 2, 1, 3]]):
    def planar(seq):
        st = []
        for x in seq:
            if st and st[-1] == x:
                st.pop()
            else:
                st.append(x)
        return not st
    ok = [i + 1 for i, s in enumerate(opts) if planar(s)]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[1, 2, 3, 3, 1, 2], [1, 3, 2, 2, 3, 1], [1, 2, 3, 2, 1, 3]]):
    ok = []
    for i, s in enumerate(opts):
        chords = []
        for v in set(s):
            a, b = [k for k, x in enumerate(s) if x == v]
            chords.append((a, b))
        cross = any(a1 < a2 < b1 < b2 or a2 < a1 < b2 < b1 for a1, b1 in chords for a2, b2 in chords)
        if not cross:
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
