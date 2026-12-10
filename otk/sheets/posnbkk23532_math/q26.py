"""ข้อ 26 — the face-connected sets of 5 cells in a 2 × 2 × 2 box fall into 2 classes under the box's rotations and reflections.

The answer is the number of classes for k cubes. ``solve`` canonicalises under the 48 symmetries; ``check`` grows shapes cell by
cell and compares by symmetric images."""

PARAMS = {'k': 5}
ANSWER = 2
VARIANTS = [{'k': 4}, {'k': 6}, {'k': 3}]
NOTE = "Reflections count as the same shape, as the stem says ('หมุนหรือพลิก')."


def solve(k=5):
    from itertools import combinations, permutations, product
    cells = list(product((0, 1), repeat=3))
    def conn(S):
        S = set(S)
        st = [next(iter(S))]
        seen = {st[0]}
        while st:
            p = st.pop()
            for q in S:
                if q not in seen and sum(abs(a - b) for a, b in zip(p, q)) == 1:
                    seen.add(q)
                    st.append(q)
        return len(seen) == len(S)
    syms = [(pm, fl) for pm in permutations(range(3)) for fl in product((0, 1), repeat=3)]
    def canon(S):
        return min(tuple(sorted(tuple(p[pm[i]] ^ fl[i] for i in range(3)) for p in S)) for pm, fl in syms)
    return len({canon(S) for S in combinations(cells, k) if conn(S)})


def check(k=5):
    from itertools import permutations, product
    cells = list(product((0, 1), repeat=3))
    def nbrs(p):
        return [q for q in cells if sum(abs(a - b) for a, b in zip(p, q)) == 1]
    shapes = {frozenset([cells[0]])}
    for _ in range(k - 1):
        shapes = {S | {q} for S in shapes for p in S for q in nbrs(p) if q not in S}
    # every connected k-set of the cube contains some cell; images under symmetries cover all positions
    mats = [(pm, fl) for pm in permutations(range(3)) for fl in product((0, 1), repeat=3)]
    allsets = {frozenset(tuple(p[pm[i]] ^ fl[i] for i in range(3)) for p in S) for S in shapes for pm, fl in mats}
    classes = []
    for S in allsets:
        imgs = {frozenset(tuple(p[pm[i]] ^ fl[i] for i in range(3)) for p in S) for pm, fl in mats}
        if not any(c in imgs for c in classes):
            classes.append(S)
    return len(classes)
