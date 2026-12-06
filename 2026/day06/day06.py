from collections import deque
data = [i.strip() for i in open('6.in')]

grid = {}
for line in data:
    a, b = line.split('-')
    a = int(a)
    b = [int(i) for i in b.split(',')]
    if a not in grid:
        grid[a] = []
    for m in b:
        grid[a].append(m)
        if m not in grid:
            grid[m] = []
        grid[m].append(a)

def dist(a, b):
    queue = deque([(a, 0)])
    seen = {a}

    while queue:
        k, d = queue.popleft()
        if k == b:
            return d
        for n in grid[k]:
            if n not in seen:
                seen.add(n)
                queue.append((n, d + 1))

def coor_dist(a,b):
    return (abs(a[0]-b[0]) + abs(a[1]-b[1]))

id = 2026
m = 700
ref = [(47,30),(29,59),(56,35)]

# find corners and edges
corners = []
edges = deque()
for g in grid:
    if len(grid[g]) == 2:
        corners.append(g)
    if len(grid[g]) == 3:
        edges.append(g)

print("Corners:", corners)


coord = {}
startcorner = corners[3]
pos = startcorner
coord[(0, 0)]  = pos

done = []
done.append(pos)

x = 1
go = True
while go:
    e = edges.popleft()
    if e in grid[pos] and e not in done:
        coord[(x, 0)] = e
        done.append(e)
        pos = e
        for c in corners:
            if e in grid[c] and c != startcorner:
                done.append(c)
                coord[(x + 1, 0)] = c
                go = False
        x += 1
    else:
        edges.append(e)

pos = startcorner
y = 1
go = True
while go:
    e = edges.popleft()
    if e in grid[pos] and e not in done:
        coord[(0, y)] = e
        done.append(e)
        pos = e
        for c in corners:
            if e in grid[c] and c != startcorner:
                coord[(0, y + 1)] = c
                done. append(c)
                go = False
        y += 1
    else:
        edges.append(e)

for y in range(1, 41):
    for x in range(1, 41):
        for g in grid:
            if g in grid[coord[(x - 1, y)]] and g in grid[coord[(x, y - 1)]] and g not in done:
                coord[(x, y)] = g
                done.append(g)
                if g == 1:
                    print("ID 1:", (x, y), "delta:", (ref[0][0] - x, ref[0][1] - y))
                    dx = ref[0][0] - x
                    dy = ref[0][1] - y
                if g == 2:
                    print("ID 2:", (x, y), "delta:", (ref[1][0] - x, ref[1][1] - y))
                if g == 3:
                    print("ID 3:", (x, y), "delta:", (ref[2][0] - x, ref[2][1] - y))
                if g == 2026:
                    print("ID 2026:", (x, y))
                    ans2x = x + dx
                    ans2y = y + dy




# ---------------------------------------------------------------------------------
# part 1 destroys grid!
while len(grid) > 1:
    mincon = 100
    outside = []

    for g in grid:
        if len(grid[g]) < mincon:
            outside = [g]
            mincon = len(grid[g])
        if len(grid[g]) == mincon and g not in outside:
            outside.append(g)

    for o in outside:
        del grid[o]

    for g in grid:
        l = []
        for x in grid[g]:
            if x not in grid:
                l.append(x)
        for y in l:
            grid[g].remove(y)

print()
for g in grid:
    print('Answer 1:', g)

print('Answer 2:', str(ans2x)+','+str(ans2y))
