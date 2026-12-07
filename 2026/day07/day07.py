from collections import deque
data = [i.strip() for i in open('7.in')]

map = {}
between = {}
fromto = {}
jump = {}
look = deque()

for d in data:
    i = d.split()
    if i[1] == 'is':
        if i[2] == 'at':
            x, y = [int(j) for j in i[3].split(',')]
            map[i[0]] = (x, y)

        if i[2] == 'between':
            between[i[0]] = (i[3],i[5])
            jump[i[3]] = (i[5], i[0])
            jump[i[5]] = (i[3], i[0])
            look.append(i[0])
            look.append(i[3])
            look.append(i[5])

        if i[3] == 'from':
            x, y = [int(j) for j in i[2].split(',')]
            fromto[i[0]] = (i[4], (x, y))
            fromto[i[4]] = (i[0], (-x, -y))
            look.append(i[0])
            look.append(i[4])




look = deque(set(look))


#while look:
for i in range(8000):
    found = False
    l = look.popleft()
    if l in between:
        if between[l][0] in map and between[l][1] in map:
            px = map[between[l][0]][0]
            py = map[between[l][0]][1]
            qx = map[between[l][1]][0]
            qy = map[between[l][1]][1]
            map[l] = (px + (qx - px) // 2, py + (qy - py) // 2)
            between.pop(l)
            found = True

    if l in fromto:
        if fromto[l][0] in map:
            px = map[fromto[l][0]][0]
            py = map[fromto[l][0]][1]
            qx = fromto[l][1][0]
            qy = fromto[l][1][1]
            map[l] = (px + qx, py + qy)
            fromto.pop(l)
            found = True

    if l in jump:
        if jump[l][0] in map and jump[l][1] in map:
            px = map[jump[l][0]][0]
            py = map[jump[l][0]][1]
            mx = map[jump[l][1]][0]
            my = map[jump[l][1]][1]
            map[l] = (mx + (mx - px), my + (my - py))
            jump.pop(l)
            found = True

    if not found and l not in look:
        look.append(l)

    if found and l == 'SHOVEL':
        print('Answer 1:', str(map['SHOVEL'][0]) + ',' + str(map['SHOVEL'][1]))

print(map['X'])
