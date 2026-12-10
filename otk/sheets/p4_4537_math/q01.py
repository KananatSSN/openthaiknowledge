"""ข้อ 1 — "สามสิบสี่ล้านเก้าแสนแปดพันเอ็ด" is 34,908,001 (option 4).

The answer is the number the Thai words name. ``solve`` parses the words; ``check`` writes each option out in Thai words and keeps the one that matches."""

PARAMS = {'text': 'สามสิบสี่ล้านเก้าแสนแปดพันเอ็ด', 'opts': [34090801, 3409801, 34900801, 34908001]}
ANSWER = 34908001
VARIANTS = [{'text': 'สามสิบสี่ล้านเก้าหมื่นแปดร้อยเอ็ด'}, {'text': 'สามล้านสี่แสนเก้าพันแปดร้อยเอ็ด'}, {'text': 'สามสิบสี่ล้านเก้าแสนแปดร้อยเอ็ด'}]


def solve(text='สามสิบสี่ล้านเก้าแสนแปดพันเอ็ด', opts=[34090801, 3409801, 34900801, 34908001]):
    D = {"หนึ่ง": 1, "เอ็ด": 1, "สอง": 2, "ยี่": 2, "สาม": 3, "สี่": 4, "ห้า": 5, "หก": 6, "เจ็ด": 7, "แปด": 8, "เก้า": 9}
    U = {"สิบ": 10, "ร้อย": 100, "พัน": 1000, "หมื่น": 10000, "แสน": 100000}
    def parse(s):
        total, part, digit, i = 0, 0, None, 0
        while i < len(s):
            for tok in sorted(list(D) + list(U) + ["ล้าน"], key=len, reverse=True):
                if s.startswith(tok, i):
                    break
            else:
                raise ValueError(s[i:])
            if tok in D:
                digit = D[tok]
            elif tok in U:
                part += (1 if digit is None else digit) * U[tok]
                digit = None
            else:
                total = (total + part + (digit or 0)) * 10 ** 6
                part, digit = 0, None
            i += len(tok)
        return total + part + (digit or 0)
    return parse(text)


def check(text='สามสิบสี่ล้านเก้าแสนแปดพันเอ็ด', opts=[34090801, 3409801, 34900801, 34908001]):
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
    hits = [x for x in opts if words(x) == text]
    return hits[0] if len(hits) == 1 else None
