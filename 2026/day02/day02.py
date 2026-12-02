prog = list(open('2.in').read().strip())
prog2 = list(open('2.in').read().strip())

way = 'roygbv'

ans1 = 0
ans2 = 0

pos = 0
while prog:
    f = prog.pop(0)
    s = 0
    while way[pos] != f or s == 0:
        pos = (pos + 1) % 6
        s += 1
    ans1 += s
print("Answer 1:", ans1)


pos = 0
while prog2:
    i = 0
    while way[pos] not in prog2:
        i += 1
        pos = (pos + 1) % 6

    prog2.pop(prog2.index(way[pos]))
    ans2 += 6 - i    
print("Answer 2:", ans2)


