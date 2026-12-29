"""ข้อ 28 — 100 · 48.01 = 4,801 kg in all, less 57 · 45 = 2,565 kg for the women, leaves 2,236 kg.

``check`` balances the men and women about the common mean."""
PARAMS = {'men': 43, 'women': 57, 'mean': 48.01, 'women_mean': 45}
ANSWER = 2236
VARIANTS = [{'women_mean': 46}, {'men': 40, 'women': 60, 'mean': 50}]


def solve(men=43, women=57, mean=48.01, women_mean=45):
    return (men + women) * mean - women * women_mean


def check(men=43, women=57, mean=48.01, women_mean=45):
    return men * (mean + women * (mean - women_mean) / men)
