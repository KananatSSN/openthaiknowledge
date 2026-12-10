"""ข้อ 10 — สี่ทุ่มครึ่ง is 22.30 in the 24-hour clock (ทุ่ม counts evening hours from 18.00), and ด่วนพิเศษ 41 leaves กรุงเทพฯ then (option 4).

The departure is given as k ทุ่ม plus m minutes. The answer is the train leaving the station at that time. ``check`` converts every timetable entry to minutes since midnight instead."""

PARAMS = {'trains': ['เร็ว 171', 'ด่วนพิเศษ 35', 'ด่วนพิเศษ 37', 'เร็ว 169', 'ด่วนพิเศษ 41'], 'table': {'กรุงเทพฯ': ['12.25', '14.20', '15.10', '15.50', '22.30'], 'ชะอำ': ['-', '-', '-', '19.48', '-'], 'หัวหิน': ['16.43', '18.26', '19.23', '20.11', '02.04'], 'ชุมพร': ['20.37', '22.28', '23.56', '00.45', '05.52']}, 'station': 'กรุงเทพฯ', 'thum': 4, 'mins': 30}
ANSWER = "ด่วนพิเศษ 41"
VARIANTS = [{'thum': 0, 'mins': 0, 'table': {'กรุงเทพฯ': ['12.25', '14.20', '15.10', '18.00', '22.30'], 'ชะอำ': ['-', '-', '-', '19.48', '-'], 'หัวหิน': ['16.43', '18.26', '19.23', '20.11', '02.04'], 'ชุมพร': ['20.37', '22.28', '23.56', '00.45', '05.52']}}, {'station': 'หัวหิน', 'thum': 1, 'mins': 23}, {'station': 'ชุมพร', 'thum': 4, 'mins': 28}]


def solve(trains=['เร็ว 171', 'ด่วนพิเศษ 35', 'ด่วนพิเศษ 37', 'เร็ว 169', 'ด่วนพิเศษ 41'], table={'กรุงเทพฯ': ['12.25', '14.20', '15.10', '15.50', '22.30'], 'ชะอำ': ['-', '-', '-', '19.48', '-'], 'หัวหิน': ['16.43', '18.26', '19.23', '20.11', '02.04'], 'ชุมพร': ['20.37', '22.28', '23.56', '00.45', '05.52']}, station='กรุงเทพฯ', thum=4, mins=30):
    hh = 18 + thum
    want = f'{hh:02d}.{mins:02d}'
    hits = [t for t, x in zip(trains, table[station]) if x == want]
    return hits[0] if len(hits) == 1 else None


def check(trains=['เร็ว 171', 'ด่วนพิเศษ 35', 'ด่วนพิเศษ 37', 'เร็ว 169', 'ด่วนพิเศษ 41'], table={'กรุงเทพฯ': ['12.25', '14.20', '15.10', '15.50', '22.30'], 'ชะอำ': ['-', '-', '-', '19.48', '-'], 'หัวหิน': ['16.43', '18.26', '19.23', '20.11', '02.04'], 'ชุมพร': ['20.37', '22.28', '23.56', '00.45', '05.52']}, station='กรุงเทพฯ', thum=4, mins=30):
    target = (18 + thum) * 60 + mins
    hits = []
    for t, x in zip(trains, table[station]):
        if x != '-':
            h, m = x.split('.')
            if int(h) * 60 + int(m) == target:
                hits.append(t)
    return hits[0] if len(hits) == 1 else None
