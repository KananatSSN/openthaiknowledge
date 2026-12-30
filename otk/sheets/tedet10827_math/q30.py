"""ข้อ 30 — The last days are 13 July, 5 August and 9 August: 137 + 58 + 98.

``check`` goes through the days; s is the sum 76."""
PARAMS = {'s': 76}
ANSWER = 293
VARIANTS = [{'s': 66}]


def solve(s=76):
    total = 0
    for first in range(1, 32):
        for last in range(first, 32):
            if (first + last) * (last - first + 1) == 2 * s:
                total += int(f'{last}7')
        july = (first + 31) * (32 - first) // 2
        for last in range(1, 32):
            if july + last * (last + 1) // 2 == s:
                total += int(f'{last}8')
    return total


def check(s=76):
    days = [(d, 7) for d in range(1, 32)] + [(d, 8) for d in range(1, 32)]
    ends = []
    for i in range(31):
        run = 0
        for d, m in days[i:]:
            run += d
            if run >= s:
                if run == s:
                    ends.append(int(str(d) + str(m)))
                break
    return sum(ends)
