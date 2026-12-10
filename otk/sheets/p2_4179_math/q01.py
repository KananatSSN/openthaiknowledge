"""ข้อ 1 — 5 beads on the hundreds rod, none on the tens and 1 on the ones show 501, ห้าร้อยเอ็ด (option 2).

The abacus is (hundreds beads, tens beads, ones beads). The answer is the number in Thai words. ``solve`` writes the words; ``check`` writes the words again place by place from the ones up and keeps the matching option."""

PARAMS = {'beads': (5, 0, 1), 'opts': ['ห้าสิบเอ็ด', 'ห้าร้อยเอ็ด', 'ห้าร้อยหนึ่ง']}
ANSWER = "ห้าร้อยเอ็ด"
VARIANTS = [{'beads': (0, 5, 1)}, {'beads': (5, 1, 0), 'opts': ['ห้าสิบเอ็ด', 'ห้าร้อยสิบ', 'ห้าร้อยเอ็ด']}, {'beads': (3, 2, 1), 'opts': ['สามร้อยยี่สิบเอ็ด', 'สามร้อยสิบสอง', 'สองร้อยสามสิบเอ็ด']}]


def solve(beads=(5, 0, 1), opts=['ห้าสิบเอ็ด', 'ห้าร้อยเอ็ด', 'ห้าร้อยหนึ่ง']):
    D = ["", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
    U = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน"]
    def below_million(x):
        s, ds = "", str(x)
        for i, ch in enumerate(ds):
            d, p = int(ch), len(ds) - 1 - i
            if d == 0:
                continue
            if p == 1:
                s += ("" if d == 1 else "ยี่" if d == 2 else D[d]) + "สิบ"
            elif p == 0:
                s += "เอ็ด" if d == 1 and len(ds) > 1 else D[d]
            else:
                s += D[d] + U[p]
        return s
    def words(x):
        if x >= 10 ** 6:
            return words(x // 10 ** 6) + "ล้าน" + below_million(x % 10 ** 6)
        return below_million(x)
    return words(100 * beads[0] + 10 * beads[1] + beads[2])


def check(beads=(5, 0, 1), opts=['ห้าสิบเอ็ด', 'ห้าร้อยเอ็ด', 'ห้าร้อยหนึ่ง']):
    names = ["", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
    units = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน"]
    n = int("".join(str(b) for b in beads))
    out = ""
    for p, d in enumerate(reversed([int(c) for c in str(n)])):
        if d == 0:
            continue
        if p == 0:
            w = "เอ็ด" if d == 1 and n >= 10 else names[d]
        elif p == 1:
            w = ("" if d == 1 else "ยี่" if d == 2 else names[d]) + "สิบ"
        else:
            w = names[d] + units[p]
        out = w + out
    hits = [w for w in opts if w == out]
    return hits[0] if len(hits) == 1 else None
