from itertools import zip_longest

def check(a):
   a = [x for x in a if (x != None and x != '?')]
   if a:
      return all([x == a[0] for x in a])
   return True

def g(s,N=10000):
 for k in range(1,N):
  chunks = [s[i:i+k] for i in range(0, len(s), k)]
  f = True
  for a in zip_longest(*chunks):
    if not check(a):
       f = False
       break
  if f:
    return k

lines = open('input.txt').read().splitlines()

print( sum([g(s) for s in lines]) )

print( g(''.join(lines)) )
