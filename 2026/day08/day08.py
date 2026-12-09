# # real input
# seed = 'vfdshmpk'
# s = 1666
# l = 16

# example
seed = 'abcde'
s = 60
l = 8

p = 100000000000000

n = 1
while len(seed) < s + l:
    letters = seed[n - 1 : 2 * n -1]
    seed += letters[::-1]
    n += 1

print('Answer 1:', seed[s - 1 : s + l - 1])



# # real input
# seed = 'vfdshmpk'
seed = 'abcde'

n = 1
# s += p

while 'abcde' not in seed[5:]:
    letters = seed[n - 1 : 2 * n -1]
    seed += letters[::-1]
    n += 1

print(seed)
print(n)
print(len(seed))

