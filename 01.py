with open('01.txt') as f:
    data = f.read().strip().split('\n')

numbers = dict()

for d in data:
    n = int(d)
    if n not in numbers.keys():
        numbers[n] = 1
    else:
        numbers[n] += 1

largest = dict(sorted(numbers.items(), key=lambda item: item[1], reverse=True))
smallest = dict(sorted(numbers.items(), key=lambda item: item[1]))

lm = 1
for i,n in enumerate(largest):
    if i == 3:
        break
    lm = lm * n

print(lm)

sm = 1
for i,n in enumerate(smallest):
    if i == 3:
        break
    sm = sm * n

print(sm)