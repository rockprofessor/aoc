data = [int(i.strip()) for i in open('1.in')]
count = {int(i.strip()): 0 for i in open('1.in')}

for i in data:
    count[i] += 1

asc = []

for i in count:
    asc.append(count[i])

asc.sort()
ans1 = 1
ans2 = 1

c = 0
while c < 3:
    x = asc.pop(-1)
    for k, v in count.items():
        if v == x:
            c += 1
            ans1 *= k
            break
    count.pop(k)

c = 0
while c < 3:
    x = asc.pop(0)
    for k, v in count.items():
        if v == x:
            c += 1
            ans2 *= k
            break
    count.pop(k)


print("Answer 1: ", ans1)
print("Answer 2: ", ans2)
