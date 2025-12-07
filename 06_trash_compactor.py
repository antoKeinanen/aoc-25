from math import prod

with open("06_data.txt") as file:
    data = file.readlines()

data = [d.replace("\n", "") for d in data]
ops = filter(bool, data[-1].split(" "))
x = len(data)-1

data = list(zip(*data[:-1]))
data = list(map(lambda s: "".join(s).strip(), data))


nums = []
buffer = []
for num in data:
    if num == "":
        nums.append(buffer)
        buffer = []
    else:
        buffer.append(num)
nums.append(buffer)
data = list(zip(ops, nums))

score = []

for op, nums in data:
    nums = map(int, filter(bool, nums))
    func = prod if op == "*" else sum
    score.append(func(nums))

print(score)
print(sum(score))

