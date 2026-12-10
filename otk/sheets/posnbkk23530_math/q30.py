"""ข้อ 30 — the seven clues leave one assignment: A มานะ ฟาร์มวัว, B ลือชัย ฟาร์มไก่, C ปันใจ ฟาร์มหมู, D เบิกบาน ฟาร์มกุ้ง.

The answer is ((surname, farm) for A, B, C, D). ``solve`` permutes surnames then farms; ``check`` assigns per person."""

PARAMS = {'c_farm': 'หมู'}
ANSWER = (("มานะ", "วัว"), ("ลือชัย", "ไก่"), ("ปันใจ", "หมู"), ("เบิกบาน", "กุ้ง"))
VARIANTS = [{'c_farm': 'วัว'}, {'c_farm': 'ไก่'}, {'c_farm': 'กุ้ง'}]
NOTE = 'Variants move นายซี to another farm; some leave several assignments, which both routes list.'


def solve(c_farm='หมู'):
    from itertools import permutations
    names = ("เบิกบาน", "ปันใจ", "มานะ", "ลือชัย")
    farms = ("วัว", "กุ้ง", "ไก่", "หมู")
    out = []
    for sn in permutations(names):
        for fm in permutations(farms):
            who = dict(zip("ABCD", zip(sn, fm)))
            by_name = {s: f for s, f in zip(sn, fm)}
            if by_name["มานะ"] in ("กุ้ง", "ไก่") or who["C"][1] != c_farm or who["D"][0] != "เบิกบาน":
                continue
            if who["C"][0] in ("ลือชัย", "มานะ") or who["B"][0] == "มานะ" or by_name["ลือชัย"] == "กุ้ง":
                continue
            out.append(tuple(who[p] for p in "ABCD"))
    return out[0] if len(out) == 1 else tuple(out)


def check(c_farm='หมู'):
    from itertools import product
    names = ("เบิกบาน", "ปันใจ", "มานะ", "ลือชัย")
    farms = ("วัว", "กุ้ง", "ไก่", "หมู")
    out = []
    for picks in product(product(names, farms), repeat=4):
        if len({p[0] for p in picks}) < 4 or len({p[1] for p in picks}) < 4:
            continue
        A, B, C, D = picks
        ok = all(not (s == "มานะ" and f in ("กุ้ง", "ไก่")) for s, f in picks)
        ok = ok and C[1] == c_farm and D[0] == "เบิกบาน" and C[0] not in ("ลือชัย", "มานะ") and B[0] != "มานะ"
        ok = ok and all(not (s == "ลือชัย" and f == "กุ้ง") for s, f in picks)
        if ok:
            out.append(picks)
    return out[0] if len(out) == 1 else tuple(out)
