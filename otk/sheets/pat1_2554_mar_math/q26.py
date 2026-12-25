"""ข้อ 26 — of the 720 who play, 90 play more than one sport: 120 − 2x = 90, x = 15 play all three. 470 play tennis, and 470 − (30 + 40 − 15) = 415.

The 250 who do not play tennis are counted among the 720. ``check`` tries x and the number who play only tennis."""
PARAMS = {'none': 30, 'one': 630, 'tp': 30, 'pb': 50, 'tb': 40, 'no_t': 250}
ANSWER = 415
VARIANTS = [{'no_t': 300}, {'one': 640}, {'none': 10}]


def solve(none, one, tp, pb, tb, no_t):
    play = 750 - none
    x = (tp + pb + tb - (play - one)) // 2
    return play - no_t - (tp + tb - x)


def check(none, one, tp, pb, tb, no_t):
    out = []
    for x in range(min(tp, pb, tb) + 1):
        for t in range(one + 1):
            # the others who play one sport, and pb − x, do not play tennis
            if one + (tp - x) + (pb - x) + (tb - x) + x + none == 750 and one - t + pb - x == no_t:
                out.append(t)
    return out[0] if len(out) == 1 else None
