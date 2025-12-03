dial = 50
count = 0

with open("01_data.txt") as file:
    lines = file.readlines()

for line in lines:
    direction = ""
    amount = ""

    for i, char in enumerate(line):
        if i == 0:
            direction = char
        else:
            amount += char

    amount = int(amount)
    print("orig amount", amount)
    if amount >= 100:
        clicks = amount // 100
        count += clicks
        print("clicks", clicks)
        amount %= 100
    print("amount", amount)

    if direction.upper() == "L":
        if amount > dial and dial != 0:
            count += 1
            print("under click")
        dial -= int(amount)
    else:
        if amount > 100-dial:
            count += 1
            print("over click")
        dial += int(amount)

    dial %= 100
    print("dial", dial)

    if dial == 0:
        print("direct click")
        count += 1
    print("===")

print("====")
print(count)
