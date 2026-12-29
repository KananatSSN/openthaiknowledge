"""Q62: without the end of the ileum bile salts are not taken back, so fat and fat-soluble vitamins are absorbed badly (ค)."""

PICTURE = {
    'bile salts': 'ileum_end',
    'juices': 'duodenum',
    'sugar': 'jejunum',
    'faeces': 'colon',
}
# place: what is special to it
FACTS = {
    'duodenum': {'bile and pancreatic juice enter'},
    'jejunum': {'most glucose and amino acids'},
    'ileum_end': {'bile salts', 'vitamin B12'},
    'colon': {'faeces form'},
}
WANTED = {
    'bile salts': lambda f: "bile salts" in f,
    'juices': lambda f: "bile and pancreatic juice enter" in f,
    'sugar': lambda f: "most glucose and amino acids" in f,
    'faeces': lambda f: "faeces form" in f,
}


def solve(case='bile salts', parts=('duodenum', 'jejunum', 'ileum_end', 'colon')):
    return parts.index(PICTURE[case]) + 1


def check(case='bile salts', parts=('duodenum', 'jejunum', 'ileum_end', 'colon')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'bile salts', "parts": ('duodenum', 'jejunum', 'ileum_end', 'colon')}
VARIANTS = [{"case": c, "parts": ('ileum_end', 'duodenum', 'colon', 'jejunum')} for c in PICTURE if c != 'bile salts']
ANSWER = solve(**PARAMS)
