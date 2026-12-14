data = [i.strip() for i in open('t.in')]

acc = 2026

for line in data:
    t = line.split()

    if len(t) == 5:
        exec('acc ='+ t[2] + t[3] + t[4])
    else:
        if eval(t[6] + t[7] + t[8]):
            exec('acc ='+ t[2] + t[3] + t[4])

print('Answer 1:', acc)
