"""ข้อ 13 — กันยายน is the 9th month (option 3).

The answer is the month's place in the year. ``check`` counts from January."""

PARAMS = {'months': ['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], 'month': 'กันยายน'}
ANSWER = 9
VARIANTS = [{'month': 'กรกฎาคม'}, {'month': 'สิงหาคม'}, {'month': 'มีนาคม'}]


def solve(months=['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], month='กันยายน'):
    return months.index(month) + 1


def check(months=['มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน', 'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม'], month='กันยายน'):
    k = 0
    for mo in months:
        k += 1
        if mo == month:
            return k
    return None
