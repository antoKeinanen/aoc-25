with open("04_data.txt") as file:
    data = file.readlines()

data = [d.strip() for d in data]

adjacent_offsets = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1)
]


def remove_rolls(data):
    score = 0
    new_data = []
    for i in range(len(data)):
        new_data.append([])
        for j in range(len(data[i])):
            count = 0
            if data[i][j] == ".":
                new_data[i].append(".")
            if data[i][j] == "@":
                for indexes in adjacent_offsets:
                    x, y = indexes
                    if 0 <= x+i < len(data) and 0 <= y+j < len(data[i]):
                        if data[i+x][j+y] == "@":
                            count += 1
                if count < 4:
                    new_data[i].append(".")
                    score += 1
                else:
                    new_data[i].append("@")
    return score, new_data

result = 0

removed, data = remove_rolls(data)
print(removed)
result += removed
while removed != 0:
    removed, data = remove_rolls(data)
    print(removed)
    result += removed

print("s:", result)