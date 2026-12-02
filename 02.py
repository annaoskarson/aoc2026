with open('02.txt') as f:
    data = f.read().strip().split('\n')[0]

ahead = 'roygbvroygbv'

# Part 1
pos = 'r'
walk = 0
for n in data:
    rob = ahead.index(pos)
    look = ahead[rob+1:]
    step = look.index(n)+1

    walk += step
    pos = n

print(walk)

# Part 2
left = dict()
for d in data:
    if d not in left:
        left[d] = 0
    left[d] += 1

def longest(col, d):
    ahead = 'roygbvroygbv'
    rob = ahead.index(col)
    look = ahead[rob+1:rob+7]

    for n in range(len(look)):
        if look[-n-1] in d and d[look[-n-1]] > 0:
            d[look[-n-1]] -= 1
            nc = look[-n-1]
            return(6-n, d, nc)

rob = 'r'
dist = 0
while True:
    if left[rob] > 0: # Gå till samma färg.
        dist += left[rob]*6
        left[rob] = 0
    if all(v == 0 for v in left.values()): # Slut på färg.
        break
    step, left, rob = longest(rob, left) # Byt färg.
    dist += step
    step = 0 # For safety.

print(dist)