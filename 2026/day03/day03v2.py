trees = [complex(x, y) for y, row in enumerate(open('3.in'))
         for x, c in enumerate(row) if c == '#']

ans1 = 0









ans2 = 0

for r in trees:
    for t in trees:
        if r != t and r + d*1j in trees: 
            d = r - t
                if t + d*1j in trees:
                    ans2 += 1

print("Answer 2:", ans2 // 4)
