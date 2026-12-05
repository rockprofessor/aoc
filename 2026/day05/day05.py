data = []
for c in open('t.in').read().strip().split():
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
        return d[:-1]


print(data)
    continue

