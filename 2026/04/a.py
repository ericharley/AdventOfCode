def check(a):
    return len(set(a) - {None, '?'}) <= 1

def g(s, N=10000):
    for k in range(1, N):
        if all(check(s[i::k]) for i in range(k)):
            return k

lines = [x.strip() for x in open('input.txt').readlines()]

print( sum([g(s) for s in lines]) )

print( g(''.join(lines)) )
