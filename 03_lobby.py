with open("03_data.txt") as file:
    data = file.readlines()


score = 0

# for row in data:
#     row = row.strip()
#     largest = (-1, -1)
#     for i, ch in enumerate(row[:-1]):
#         n = int(ch)
#         if n > largest[0]:
#             largest = (n, i)

#     second = -1
#     for i in range(largest[1] + 1, len(row)):
#         n = int(row[i])
#         if n > second:
#             second = n

#     n = largest[0]*10 + second
#     print(n)
#     score += n

for row in data:
    row = row.strip()
    k = 12
    largest = [-1 for _ in range(k)]
    cycle = 1
    last_index = -1

    for j in range(k):
        for i in range(last_index+1, len(row)-(k-cycle)):
            n = int(row[i])
            if n > largest[j]:
                largest[j] = n
                last_index = i
        cycle += 1

    print(largest)

    largest = reversed(largest)
    score += sum([n*(10**i) for i, n in enumerate(largest)])


print(score)
