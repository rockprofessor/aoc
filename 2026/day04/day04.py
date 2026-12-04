codes = [i.strip() for i in open('4.in')]

def prog(x, l):
    count = []
    for i in range(l):
        count.append(set(x[i]))

    for j in range(1, len(x) // l + 1):
        y = x[:l]
        z = x[j * l : j * l + l]
        k = 0

        for k in range(len(y)):
            count[k].add(y[k])
        for k in range(len(z)):
            count[k].add(z[k])

    for k in count:
        if '?' not in k and len(k) > 1 or '?' in k and len(k) > 2:
            return False
    return True

ans1 = 0
for bar in codes:
    go = False
    k = 0
    while not go:
        k += 1
        go = prog(bar, k)
    ans1 += k
print('Answer 1:', ans1)


newbar = ''.join(codes)

go = False
k = 0
while not go:
    k += 1
    go = prog(newbar, k)
print('Answer 2:', k)

