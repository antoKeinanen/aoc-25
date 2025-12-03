def is_repeated(string: str):
    for i in range(1, len(string)):
        if len(string) % i != 0:
            continue
        n = len(string) // i
        s = string[:i]
        if s*n == string:
            return True
    return False


with open("02_data.txt") as file:
    data = file.read().split(",")

print(data)

score = 0

for id_range in data:
    start, end = id_range.split("-")
    start, end = int(start), int(end)
    for id in range(start, end+1):
        if is_repeated(str(id)):
            score += id
print(score)
