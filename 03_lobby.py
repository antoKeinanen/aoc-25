with open("03_data.txt") as file:
    data = file.readlines()

k = 12
score = 0
for row in data:
    row = row.strip()
    largest = [-1]*k
    cycle = 1
    last_index = -1

    for j in range(k):
        for i in range(last_index+1, len(row)-(k-j+1)):
            n = int(row[i])
            if n > largest[j]:
                largest[j] = n
                last_index = i
        cycle += 1

    largest = reversed(largest)
    score += sum([n*(10**i) for i, n in enumerate(largest)])


print(score)
