"""ข้อ 1 — "เจ็ดล้านหกแสนสามพันสี่ร้อยยี่สิบเอ็ด" is 7,603,421, written ๗,๖๐๓,๔๒๑ (option 2).

The answer is the number the words name (the option shows it in Thai digits). ``solve`` parses the words; ``check`` reads each option's Thai digits, writes the number out in words, and keeps the match."""

PARAMS = {'text': 'เจ็ดล้านหกแสนสามพันสี่ร้อยยี่สิบเอ็ด', 'opts': ['๗,๖๐๓,๒๒๑', '๗,๖๐๓,๔๒๑', '๗,๖๐๓,๒๔๑', '๗,๖๓๐,๔๒๑']}
ANSWER = 7603421
VARIANTS = [{'text': 'เจ็ดล้านหกแสนสามพันสองร้อยยี่สิบเอ็ด'}, {'text': 'เจ็ดล้านหกแสนสามหมื่นสี่ร้อยยี่สิบเอ็ด'}, {'text': 'เจ็ดล้านหกแสนสามพันสองร้อยสี่สิบเอ็ด'}]


def solve(text='เจ็ดล้านหกแสนสามพันสี่ร้อยยี่สิบเอ็ด', opts=['๗,๖๐๓,๒๒๑', '๗,๖๐๓,๔๒๑', '๗,๖๐๓,๒๔๑', '๗,๖๓๐,๔๒๑']):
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


def check(text='เจ็ดล้านหกแสนสามพันสี่ร้อยยี่สิบเอ็ด', opts=['๗,๖๐๓,๒๒๑', '๗,๖๐๓,๔๒๑', '๗,๖๐๓,๒๔๑', '๗,๖๓๐,๔๒๑']):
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
    thai = "๐๑๒๓๔๕๖๗๘๙"
    nums = [int("".join(str(thai.index(c)) for c in o if c in thai)) for o in opts]
    hits = [x for x in nums if words(x) == text]
    return hits[0] if len(hits) == 1 else None
