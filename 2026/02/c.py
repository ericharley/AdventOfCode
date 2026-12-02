p = open('input.txt').read().strip()

def ff(s):
  return ''.join(c * s.count(c) for c in "rvbgyo")

def d(s):
    i, dd = 0, 0

    for c in s:
        f = "roygbv".index(c)
        dd += (f - i - 1) % 6 + 1
        i = f

    return dd

print(d(p))
print(d(ff(p)))
