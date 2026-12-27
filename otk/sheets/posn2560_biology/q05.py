"""Q5: how many megaspore mother cells give 320 tomato seeds? One each: three of
the four megaspores break down, and the survivor makes one egg, so one seed.
The generator also asks for the microspore mother cells, which make four pollen
grains each, with one grain needed per seed."""


def solve(seeds=320):
    return seeds, -(-seeds // 4)


def check(seeds=320):
    """Run the meioses one at a time until there are enough of each."""
    megaspore_mothers = eggs = 0
    while eggs < seeds:
        megaspore_mothers += 1
        megaspores = 2 * 2
        eggs += megaspores - 3
    microspore_mothers = pollen = 0
    while pollen < seeds:
        microspore_mothers += 1
        pollen += 2 * 2
    return megaspore_mothers, microspore_mothers


PARAMS = {"seeds": 320}
VARIANTS = [{"seeds": 40}, {"seeds": 200}, {"seeds": 1000}]
ANSWER = solve(**PARAMS)
