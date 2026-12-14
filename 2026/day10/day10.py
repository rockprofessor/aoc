o = open('t.in').read().split('\n\n')

grids = [
    {
        (x, y): c
        for y, row in enumerate(g.splitlines())
        for x, c in enumerate(row)
    }
    for i, g in enumerate(o)
]

def look(p, i):
    (x, y) = p
    r = []
    for (dx, dy) in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if grids[i][(x + dx, y + dy)] == '.':
            r.append((x + dx, y + dy))
    return r

print(look((7, 1),0))

n = 0

robots = []
for p in grids[n]:
    if grids[n][p] == '@':
        robots.append(p)

print(robots)
for r in robots:


