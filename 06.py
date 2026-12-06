with open('06.txt') as f:
    data = f.read().strip().split('\n')

themap = {}
for d in data:
    a,nbs = d.split('-')
    nbs = list(map(int, nbs.split(',')))
    a = int(a)
    if a not in themap:
        themap[a] = nbs
    else:
        themap[a] += nbs
    for n in nbs:
        if n not in themap:
            themap[n] = []
        themap[n].append(a)

corners = set()
for light in themap:
    if len(themap[light]) < 3:
        corners.add(light)

# Från hörnen, räkna ut manhattandistansen till alla andra ställen.
# Den lampa som har samma manhattandistans från alla hörn finns i mitten.

def distance(c):
    ds = {}
    queue = []
    queue.append((c,0))
    while queue:
        this, d = queue.pop()
        if this not in ds or d < ds[this]:
            ds[this] = d
            for next in themap[this]:
                queue.append((next, d+1))
    return(ds)

distmap = {}
for c in corners:
    distmap[c] = distance(c)

def eqdist(ds, l): # {624: {123:2, 234:5 ...}, 222: {... }
    ldist = []
    for d in ds:
        ldist.append(ds[d][l])
    if len(set(ldist)) <= 1:
        return(True)
    return(False)

for l in themap:
    if eqdist(distmap, l):
        print('Middle:', l)
        break # Del 1 är klar.

# Utgå från hörnen. Vi vet hur långt det är till
# alla lampor. Hm.

size = 41 # Längden av en sida.

#A, B, C, D = list(distmap.values())
# Trying until I get the correct orientation ...
#A, D, C, B = list(distmap.values()) # Den här visade sig vara rätt.

# Looping instead to find the correct orientation.
square = list(distmap.values())

from itertools import permutations
options = permutations(square)

def row(p):
    r = (A[p] - D[p] + size-1) // 2
    return(r)

def col(p):
    c = (A[p] - B[p] + size-1) // 2
    return(c)

for opt in options:
    A,B,C,D = opt

    thegrid = {}
    for p in themap:
        r, c = row(p), col(p)
        thegrid[p] = (r,c)

# Testa permutationer av hörnen tills det blir samma diff-värden för rad för 
# alla tre kända och för kolumn för alla tre kända.
# Sen är vi hemma och 2026 kan plocka fram koordinaten för 2026.

    if thegrid[1][0]-47 == thegrid[2][0]-29 == thegrid[3][0]-56 and \
        thegrid[1][1]-30 == thegrid[2][1]-59 == thegrid[3][1]-35:
        # This is the correct orientation.
        print(str(2026) + ': ' + str(thegrid[2026][0]-(thegrid[1][0]-47)) + ',' +
            str(thegrid[2026][1]-(thegrid[1][1]-30)))
        break