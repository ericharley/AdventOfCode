p = open('input.txt').read().strip()
r = 'roygbv'*999999

i,d = 0, 0
for c in p:
  f = r.find(c,i+1)
  d += (f - i)
  i = f

print(d)