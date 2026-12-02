def ff(s):
 b = { "r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5 }
 a = { v:k for k,v in b.items() }
 return ''.join(sorted(s, key=b.get, reverse=True))

r = 'roygbv'*999
def d(s):
  i,dd = 0, 0
  for c in s:
   f = r.find(c,i+1)
   dd += (f - i)
   i = f
  return dd

for p in open('input.txt').readlines():
  p = p.strip()
  print(d(p))
  print(d(ff(p)))

