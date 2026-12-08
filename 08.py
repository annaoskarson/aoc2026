with open('08.txt') as f:
    s, ps, pl = f.read().strip().split('\n')

s = s.split(': ')[1]
ps = int(ps.split(': ')[1])
pl = int(pl.split(': ')[1])
print(s, ps, pl)

def step(word, step):
    new = word + word[step-1:step-1+step][::-1]
    return(new)

def decode(w, ps, pl):
    pw = w[ps-1:ps-1+pl]
    return(pw)

word = s
i = 1
while len(word) < ps+pl:
    #print(word)
    word = step(word,i)
    i = i+1

print(decode(word,ps,pl))

ps = ps + 100000000000000
wl = len(s)
i = 1
j = 1
shortword = s
while wl < ps+pl:
    while len(shortword) < i*2+1:
        shortword = step(shortword, j)
        j += 1
    wl = wl + i
    i += 1

skip = wl - ps - pl
print(shortword[i + skip -1: i + skip + pl-1] [::-1])
