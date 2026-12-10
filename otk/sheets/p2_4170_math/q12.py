"""ข้อ 12 — สิงหาคม is the 8th month (option 1).

The answer is the month's place in the year. ``check`` counts from January."""

PARAMS = {'months': ['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], 'month': 'สิงหาคม'}
ANSWER = 8
VARIANTS = [{'month': 'ตุลาคม'}, {'month': 'เมษายน'}, {'month': 'ธันวาคม'}]


def solve(months=['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], month='สิงหาคม'):
    return months.index(month) + 1


def check(months=['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], month='สิงหาคม'):
    k = 0
    for mo in months:
        k += 1
        if mo == month:
            return k
    return None
