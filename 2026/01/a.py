from collections import Counter
from math import prod

lines = [int(x) for x in open('input.txt').readlines()]
most_common = Counter(lines).most_common()

n = 3
print( prod([x for x,_ in most_common[:n ]]) )
print( prod([x for x,_ in most_common[-n:]]) )

