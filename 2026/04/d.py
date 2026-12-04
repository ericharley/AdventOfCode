def g(s, N=10000):
    return next(k for k in range(1, N)
                if all(len(set(s[i::k]) - {'?'}) <= 1 for i in range(k)))

lines = open('input.txt').read().splitlines()

print( sum([g(s) for s in lines]) )

print( g(''.join(lines)) )
