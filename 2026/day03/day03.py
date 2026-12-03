grid = {(x,y): c for y, row in enumerate(open('3.in')) for x, c in enumerate(row)}
size =  len([i.strip() for i in open('3.in')])
trees = []

for t in grid:
    if grid[t] == '#':
        trees.append(t)

ans1 = 0
for t in trees:
    x = t[0]
    y = t[1]

    for i in range(1, size - x):
        if (x + i, y) in trees:
            if (x, y + i) in trees and (x + i, y + i) in trees:
                ans1 += 1

print('Answer 1:', ans1)

ans2 = 0
for r in trees:
    rx = r[0]
    ry = r[1]
    for s in trees:
        if r != s:
            sx = s[0]
            sy = s[1]
            dx = sx - rx
            dy = sy - ry
            if (rx - dy, ry + dx) in trees and (sx - dy, sy + dx) in trees:
                ans2 += 1

print('Answer 2:', ans2 // 4)
