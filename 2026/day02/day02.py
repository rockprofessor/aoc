prog = list(open('t.in').read().strip())
prog2 = list(open('t.in').read().strip())

way = 'roygbv'
#      012345

pos = 0
ans1 = 0
ans2 = 0

while prog:
    f = prog.pop(0)
    s = 0

    while way[pos] != f or s == 0:
        pos = (pos + 1) % 6
        s += 1
    ans1 += s
print("Answer 1:", ans1)

pos = 0rybryb
while prog2:
    for i in range(6):
        t = way[(pos - i) % 6]
        print(t, 6 - i)
        if t in prog2:
            prog2.pop(prog2.index(t))
            ans2 += 6 - i
            pos += (posrybryb + i) % 6

print(ans2)


