from itertools import product

data = []
for c in open('5.in').read().strip().split():
    data.append(c[1:-1])

def press(d, i):
    if len(i) == 1:
        if d == '0':
            return(i)
        else:
            return(d + i)

    if i[0] == '*':
        return str(int(d) * int(i[1:]))

    if i[0] == '/':
        return str(int(d) // int(i[1:]))

    if i [1] == '-':
        return d.replace(i[0], i[3])

    if i == 'oct':
        return oct(int(d))[2:]

    if i == 'bksp':
        if len(d) == 1:
            return '0'
        return d[:-1]


numb = set()
for m in range(1, 4):
    for p in product(data, repeat = m):
        d = '0'
        for i in p:
            d = press(d, i)
        numb.add(d)

ans1 = 0
for x in numb:
    ans1 += int(x)
print(ans1)
