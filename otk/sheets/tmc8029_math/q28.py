"""ข้อ 28 — In the order restaurant, statue, toilet, garden each of the four walks leaves out one part of the round, so together they are 3 rounds:
69/3 = 23.

``check`` places the four points on a round; times are garden–toilet, restaurant–garden, statue–restaurant and toilet–statue."""
PARAMS = {'times': (20, 16, 14, 19)}
ANSWER = 23
VARIANTS = [{'times': (20, 16, 18, 21)}]


def solve(times=(20, 16, 14, 19)):
    return sum(times) // 3


def check(times=(20, 16, 14, 19)):
    gt, rg, sr, ts = times
    for lap in range(max(times) + 1, 200):
        for statue in range(1, lap):                        # the restaurant is at 0
            for toilet in range(statue + 1, lap):
                if toilet < rg < lap and (toilet - rg) % lap == gt and -statue % lap == sr and (statue - toilet) % lap == ts:
                    return lap

