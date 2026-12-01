from functools import lru_cache
data = [i.strip() for i in open('11.in')]

graph = {}
for line in data:
    device, out = line.split(': ')
    graph[device] = out.split()

def go(pos):
    if pos == 'dac':
        return 1
    s = 0
    for x in graph[pos]:
        s += go(x)
    return s

lru_cache(maxsize = None)
def go2(pos, fft = False, dac = False):
    if pos == 'fft':
        fft = True
    elif pos == 'dac':
        dac = True
    elif pos == 'out':
        if fft and dac:
            return 1
        return 0
    s = 0
    for look in graph[pos]:
        s += go2(look, fft, dac)
    return s

print('Answer 1:', go('you'))
print('Answer 2:', go2('svr'))

