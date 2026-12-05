with open('05.txt') as f:
    data = f.read().strip()
buttons = [d.replace('[', '').strip() for d in data.split(']')][:-1]

def mw_press(b, val):
    if b == 'bksp':
        val = str(val)[-1]
        if val == '':
            return(0)
        return(int(val))
    if b == 'oct':
        return(int(oct(val)[2:]))
    if '->' in b:
        b = b.replace('->', ',').split(',')
        val = str(val).replace(str(b[0]), str(b[1]))
        return(int(val))
    if '/' in b:
        b = int(b[1:])
        return(int(val/b))
    if '*' in b:
        b = int(b[1:])
        return(val * b)
    val = str(val) + str(b)
    return(int(val))

# Part 1.
numbers = {}
val = 0
for fst in buttons:
    val = 0
    val = mw_press(fst, val)
    numbers[val] = [fst]
    for snd in buttons:
        val2 = mw_press(snd, val)
        numbers[val2] = [fst, snd]
        for thd in buttons:
            val3 = mw_press(thd, val2)
            numbers[val3] = [fst, snd, thd]

print(sum(numbers.keys()))

# Part 2.
def valid(a):
    return(a<=9999)

numbers = set([0])
queue = []
for b in buttons:
    queue.append((b, 0))
while queue:
    nextb, val = queue.pop()
    new = mw_press(nextb, val)
    if valid(new) and new not in numbers:            
        numbers.add(new)
        for b in buttons:
            queue.append((b, new))

print(sum(numbers))