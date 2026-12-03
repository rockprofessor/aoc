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





