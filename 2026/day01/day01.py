data = [int(i.strip()) for i in open('1.in')]
count = {int(i.strip()): 0 for i in open('1.in')}

for i in data:
    count[i] += 1

id = []
c  = []

ans1 = 1
ans2 = 1

for i in count:
    id.append(i)
    c.append(count[i])

for i in range(3):
    x = c.index(max(c))
    c.pop(x)
    ans1 *= id.pop(x)

    y = c.index(min(c))
    c.pop(y)
    ans2 *= id.pop(y)

print("Answer1: ", ans1)
print("Answer2: ", ans2)
