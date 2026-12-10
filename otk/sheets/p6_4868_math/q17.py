"""ข้อ 17 — sport 800, art 400, guides 300, music 500: only "guides have 200 fewer than music" is true (option 3).

The statements are: 1 sport is smallest; 2 art exceeds music by 100; 3 guides are 200 below music; 4 music exceeds art by 200. The
answer is the true statement's number. ``check`` sorts and subtracts."""

PARAMS = {'sport': 800, 'art': 400, 'guide': 300, 'music': 500}
ANSWER = 3
VARIANTS = [{'guide': 400, 'art': 300}, {'music': 600}, {'sport': 100, 'art': 500, 'guide': 300, 'music': 900}]
NOTE = 'The counts are read from the pie chart. Variants keep exactly one statement true.'


def solve(sport=800, art=400, guide=300, music=500):
    truth = {1: sport < min(art, guide, music), 2: art - music == 100, 3: music - guide == 200, 4: music - art == 200}
    hits = [k for k, t in truth.items() if t]
    assert len(hits) == 1
    return hits[0]


def check(sport=800, art=400, guide=300, music=500):
    counts = {"sport": sport, "art": art, "guide": guide, "music": music}
    smallest = sorted(counts, key=counts.get)[0]
    truth = [smallest == "sport", counts["art"] == counts["music"] + 100, counts["guide"] + 200 == counts["music"], counts["art"] + 200 == counts["music"]]
    hits = [k + 1 for k, t in enumerate(truth) if t]
    return hits[0] if len(hits) == 1 else None
