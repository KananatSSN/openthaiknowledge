"""ข้อ 8 — 9:35 in the daytime is said เก้าโมงสามสิบห้านาที (option 2).

The answer is the spoken Thai time (ตี for 1–5 at night, โมง for the morning, บ่าย…โมง, …โมงเย็น, …ทุ่ม) for (h, m) in 24-hour time. ``solve`` builds the phrase; ``check`` reads each option back into (hours, minutes) and keeps the match."""

PARAMS = {'h': 9, 'm': 35, 'opts': ['สามทุ่มสามสิบห้านาที', 'เก้าโมงสามสิบห้านาที', 'เก้าโมงสามสิบนาที']}
ANSWER = "เก้าโมงสามสิบห้านาที"
VARIANTS = [{'h': 21}, {'m': 30}, {'h': 14, 'm': 10, 'opts': ['บ่ายสองโมงสิบนาที', 'สองโมงสิบนาที', 'สองทุ่มสิบนาที']}]


def solve(h=9, m=35, opts=['สามทุ่มสามสิบห้านาที', 'เก้าโมงสามสิบห้านาที', 'เก้าโมงสามสิบนาที']):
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
    def spoken(h, m):
        if 1 <= h <= 5:
            s = "ตี" + words(h)
        elif 6 <= h <= 11:
            s = words(h) + "โมง"
        elif h == 12:
            s = "เที่ยง"
        elif 13 <= h <= 15:
            s = "บ่าย" + words(h - 12) + "โมง"
        elif 16 <= h <= 18:
            s = words(h - 12) + "โมงเย็น"
        elif 19 <= h <= 23:
            s = words(h - 18) + "ทุ่ม"
        else:
            s = "เที่ยงคืน"
        return s + (words(m) + "นาที" if m else "")
    return spoken(h, m)


def check(h=9, m=35, opts=['สามทุ่มสามสิบห้านาที', 'เก้าโมงสามสิบห้านาที', 'เก้าโมงสามสิบนาที']):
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
    def back(s):
        m = 0
        if s.endswith("นาที"):
            s = s[:-4]
            for cut in range(1, len(s)):
                try:
                    m = parse(s[cut:])
                    head = s[:cut]
                    if head.endswith(("โมง", "ทุ่ม", "เย็น")) or head.startswith("ตี") and parse(head[2:]):
                        s = head
                        break
                except (ValueError, StopIteration):
                    continue
        if s.startswith("ตี"):
            return (parse(s[2:]), m)
        if s.startswith("บ่าย"):
            return (12 + parse(s[4:-3]), m)
        if s.endswith("โมงเย็น"):
            return (12 + parse(s[:-7]), m)
        if s.endswith("ทุ่ม"):
            return (18 + parse(s[:-4]), m)
        if s.endswith("โมง"):
            return (parse(s[:-3]), m)
        return None
    hits = [o for o in opts if back(o) == (h, m)]
    return hits[0] if len(hits) == 1 else None
