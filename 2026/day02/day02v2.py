prog = list(open('2.in').read().strip())

l = len(prog)
way = 'roygbv'

ans = 0

pos = 0
while prog:
    f = prog.pop(0)
    s = 0
    while way[pos] != f or s == 0:
        pos = (pos + 1) % 6
        s += 1
    ans += s

print("Answer 1:", ans)
print("Answer 2:", l * 6 - 5)
