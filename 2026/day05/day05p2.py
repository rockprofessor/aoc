from functools import lru_cache

data = []
for c in open('5.in').read().strip().split():
    data.append(c[1:-1])

@lru_cache(maxsize=None)
def press(d, i):
    if len(i) == 1:
        if d == '0':
            return(i)
        if len(d) == 4:
            return d
        return(d + i)

    if i[0] == '*':
        new = str(int(d) * int(i[1:]))
        if len(new) > 4:
            return d
        return new

    if i[0] == '/':
        return str(int(d) // int(i[1:]))

    if i [1] == '-':
        return d.replace(i[0], i[3])

    if i == 'oct':
        new = oct(int(d))[2:]
        if len(new) > 4:
            return d
        return new

    if i == 'bksp':
        if len(d) == 1:
            return '0'
        return d[:-1]


m = 1
numb = set('0')
go = True

while go:
    old = len(numb)
    new = []
    for n in numb:
        for comm in data:
            x = press (n, comm)
            if x not in numb:
                new.append(press(n, comm))
    if not new:
        go = False
    while new:
        numb.add(new.pop())
    if m == 3:
        print("Answer 1:", sum(int(i) for i in numb))
    m += 1

print("Answer 2:", sum(int(i) for i in numb))
