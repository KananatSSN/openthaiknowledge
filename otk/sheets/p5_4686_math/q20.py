"""ข้อ 20 — January (8,474 visitors) is the highest point of the line graph (option 2).

The answer is the month with the largest value. ``check`` compares each month with all the others."""

PARAMS = {'months': ['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.'], 'vals': [8474, 7322, 5567, 4861, 3269, 4191, 7779]}
ANSWER = "ม.ค."
VARIANTS = [{'vals': [8474, 7322, 5567, 4861, 3269, 4191, 8779]}, {'vals': [474, 7322, 5567, 4861, 3269, 4191, 7779]}, {'vals': [1, 2, 3, 9, 3, 2, 1]}]


def solve(months=['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.'], vals=[8474, 7322, 5567, 4861, 3269, 4191, 7779]):
    return months[vals.index(max(vals))]


def check(months=['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.'], vals=[8474, 7322, 5567, 4861, 3269, 4191, 7779]):
    for m, v in zip(months, vals):
        if all(v >= w for w in vals):
            return m
    return None
