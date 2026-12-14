grid = {(x,y): c for y, row in enumerate(open('t.in').read().splitlines()) for x, c in enumerate(row)}

print(grid)
