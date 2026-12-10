"""ข้อ 17 — from the bar chart, June (87,854 cars) is second to March (95,082) (option 2).

The answer is the month with the second-largest value. ``check`` removes the largest and takes the largest of the rest."""

PARAMS = {'months': ['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.'], 'vals': [66545, 75466, 95082, 79206, 84965, 87854, 81946]}
ANSWER = "มิ.ย."
VARIANTS = [{'vals': [66545, 75466, 95082, 79206, 89965, 87854, 81946]}, {'vals': [96545, 75466, 95082, 79206, 84965, 87854, 81946]}, {'vals': [5, 9, 3, 7, 8, 2, 1]}]


def solve(months=['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.'], vals=[66545, 75466, 95082, 79206, 84965, 87854, 81946]):
    order = sorted(range(len(vals)), key=lambda i: -vals[i])
    return months[order[1]]


def check(months=['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.'], vals=[66545, 75466, 95082, 79206, 84965, 87854, 81946]):
    rest = list(zip(vals, months))
    rest.remove(max(rest))
    return max(rest)[1]
