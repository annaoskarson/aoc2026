with open('04.txt') as f:
    data = f.read().strip().split('\n')

def wks(a,b):
    for i,ch in enumerate(a):
        if i >= len(b): # last string has ended.
            return(True)
        if ch == b[i] or ch == '?' or b[i] == '?':
            pass
        else:
            return(False)
    return(True)

def equalbits(s, l):
    return(list(s[0+i:i+l] for i in range(0,len(s), l)))

def testprint(bc, i):
    parted = equalbits(bc,i)
    for j in range(len(parted)):
        for k in range(j, len(parted)):
            prints = wks(parted[j], parted[k])
            if not prints:
                return(False)
    return(True)

ans1 = 0
for bc in data:
    if len(bc) == 1: # Maybe if the string is very short?!
        ans1 += 1
        break
    for i in range(1, len(bc)+1):
        this = testprint(bc,i)
        if this:
            ans1 += i
            break
        
print(ans1)

data = [''.join(data)]

ans2 = 0
for bc in data:
    for i in range(1, len(bc)+1):
        this = testprint(bc,i)
        if this:
            ans2 += i
            break
        
print(ans2)