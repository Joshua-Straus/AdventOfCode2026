counts = {}
with open('input.txt', encoding='UTF-8') as file:
    for line in file:
        num = int(line.strip())
        counts[num] = counts.get(num, 0) + 1
counts = list(counts.items())
counts.sort(key = lambda x: x[1], reverse=True) #can use counts.get()
output = 1
for i in range(3):
    print(counts[i][1])
    output *= counts[i][0]
print(output)
