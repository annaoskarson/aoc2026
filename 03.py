with open('03.txt') as f:
    data = f.read().strip().split('\n')

themap = set()
for r,row in enumerate(data):
    for c,pos in enumerate(row):
        if pos == '#':
            themap.add((r,c))

import os
import time
import termcolor
def pprint(m, points):
    os.system('cls' if os.name == 'nt' else 'clear')
    rs = len(data)
    cs = len(data[0])
    for row in range (rs):
        line = ''
        for col in range(cs):
            if (row,col) in points:
                line += '█'
                #line += termcolor.colored('█', 'yellow')
            elif (row,col) in m:
                line += '░'
            else:
                line += ' '
        print(line)
    time.sleep(0.5)
# Skulle behöva färglägga mer, typ hela ytan eller omkretsen eller nåt.
# Som det är nu syns det för dåligt.

# Part 1
# Investigate every point on the same row
squares = []
for (r,c) in themap:
    samerow = [(r1,c1) for (r1,c1) in themap if r1 == r and c1 != c]    

    for (r1,c1) in samerow:
        d = c1 - c
        corner1 = (r,c)
        corner2 = (r1,c1)
        corner3 = (r+d, c)
        corner4 = (r+d, c1)
        if corner3 in themap and corner4 in themap:
            sq = set([corner1, corner2, corner3, corner4])
            if sq not in squares:
                squares.append(sq)
                #pprint(themap, sq)

print(len(squares))

input('Vidare till del 2')
# Part 2
# Squares can be rotated?!
# We can now not only check samerow.

def issquare(p1,p2):
    r1,c1 = p1
    r2,c2 = p2
    rd = r2-r1
    cd = c1-c2

    p3 = (r2-cd, c2-rd)
    p4 = (r1-cd, c1-rd)

    if p3 in themap and p4 in themap:
        sq = set([p1,p2,p3,p4])
        return(sq, True)
    return(set(), False)

squares = []
for (r,c) in themap:

    for (r1,c1) in themap:
        if (r1,c1) != (r,c):
            sq, yes = issquare((r,c), (r1,c1))
            # sq should be a set!
            if yes and sq not in squares:
                squares.append(sq)
                #pprint(themap, sq)

print(len(squares))