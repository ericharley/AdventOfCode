lines = [int(x) for x in open('input.txt').readlines()]
mc = sorted(set(lines), key=lines.count)

print( mc[-3]*mc[-2]*mc[-1] )
print( mc[ 0]*mc[ 1]*mc[ 2] )
