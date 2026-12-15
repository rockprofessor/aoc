o = open('10.in').read().split('\n\n')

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
        if grids[i][(x + dx, y + dy)] == '.' or grids[i][(x + dx, y + dy)] == 'S':
            r.append((x + dx, y + dy))
    return r

ans1 = 1
for n in range(len(grids)):
    s = 0
    robots = []
    for p in grids[n]:
        if grids[n][p] == '@':
            robots.append(p)
 
    for r in robots:
        visited = set()
        ways = [[r]]
        visited.add(r)
        go = True
        while go:
            new = []
            while ways:
                way = ways.pop()
                for l in look(way[-1], n):
                    if grids[n][l] == 'S':
                        way.append(l)
                        s += len(way) -1
                        go = False
                    elif l not in visited:
                        new.append(way + [l])
                        visited.add(l)
            for z in new:
                ways.append(z)
    ans1 *= s
print(ans1)



