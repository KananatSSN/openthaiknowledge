"""ข้อ 14 — the month between ตุลาคม and ธันวาคม is พฤศจิกายน (option 3).

The answer is the month between a and b (two apart). ``check`` looks for the month whose neighbours are a and b."""

PARAMS = {'months': ['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], 'a': 'ตุลาคม', 'b': 'ธันวาคม'}
ANSWER = "พฤศจิกายน"
VARIANTS = [{'a': 'มกราคม', 'b': 'มีนาคม'}, {'a': 'สิงหาคม', 'b': 'ตุลาคม'}, {'a': 'เมษายน', 'b': 'มิถุนายน'}]


def solve(months=['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], a='ตุลาคม', b='ธันวาคม'):
    i, j = months.index(a), months.index(b)
    return months[(i + j) // 2] if j - i == 2 else None


def check(months=['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], a='ตุลาคม', b='ธันวาคม'):
    for k in range(1, len(months) - 1):
        if months[k - 1] == a and months[k + 1] == b:
            return months[k]
    return None
