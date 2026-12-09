"""ข้อ 11 — (A × B) ∩ (B × C) ∩ (C × B) = (A ∩ B ∩ C) × (B ∩ C). The counts give A ∩ B only = 2, A ∩ C only = 0 and B ∩ C only = 3,
so n(B ∩ C) = 8 and the answer is 5 · 8 = 40.

The answer is the count. ``check`` tries every Venn diagram and builds the sets."""

PARAMS = {'each': 12, 'union': 21, 'ac': 5, 'abc': 5, 'a_only': 5}
ANSWER = 40
VARIANTS = [{'union': 20}, {'a_only': 4}, {'each': 13, 'union': 22}]


def solve(each=12, union=21, ac=5, abc=5, a_only=5):
    ac_only = ac - abc
    ab_only = each - a_only - ac_only - abc
    # B only + BC only = each − ab_only − abc ; C only + BC only = each − ac_only − abc ; with the union:
    s_b, s_c = each - ab_only - abc, each - ac_only - abc
    rest = union - each                         # B only + C only + BC only
    bc_only = s_b + s_c - rest
    return abc * (bc_only + abc)


def check(each=12, union=21, ac=5, abc=5, a_only=5):
    from itertools import product
    out = set()
    for ab_, bc_, b_, c_ in product(range(0, 15), repeat=4):
        regions = {"a": a_only, "ab": ab_, "ac": ac - abc, "abc": abc, "b": b_, "c": c_, "bc": bc_}
        A = sum(v for k, v in regions.items() if "a" in k)
        B = sum(v for k, v in regions.items() if "b" in k)
        C = sum(v for k, v in regions.items() if "c" in k)
        if A == B == C == each and sum(regions.values()) == union and min(regions.values()) >= 0:
            idx, sets = 0, {"A": set(), "B": set(), "C": set()}
            for k, v in regions.items():
                for _ in range(v):
                    for s in k:
                        sets[s.upper()].add(idx)
                    idx += 1
            P = {(x, y) for x in sets["A"] for y in sets["B"]} & {(x, y) for x in sets["B"] for y in sets["C"]} & {(x, y) for x in sets["C"] for y in sets["B"]}
            out.add(len(P))
    return out.pop() if len(out) == 1 else None
