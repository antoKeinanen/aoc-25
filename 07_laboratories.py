from copy import copy

with open("07_data.txt") as file:
    data = file.read()


def part1(data: str):
    data = data.splitlines()
    beams = [data[0].find("S")]
    score = 0
    for row in data[1:]:
        new_beams = []
        for i, ch in enumerate(row):
            if ch == "^" and i in beams:
                score += 1
                new_beams.extend([i-1, i+1])
            elif i in beams:
                new_beams.append(i)
        beams = new_beams
        for i in range(len(row)):
            if i in new_beams:
                print("|", end="")
            else:
                print(".", end="")
        print()
    print(score)


def part2(data: str):
    data = data.splitlines()
    beams = [0] * len(data[0]) 
    beams[data[0].find("S")] = 1

    print(beams)

    for row in data[1:]:
        new_beams = copy(beams)
        for i, ch in enumerate(row):
            if ch == "^" and beams[i] > 0:
                new_beams[i+1] += beams[i]
                new_beams[i-1] += beams[i]
                new_beams[i] = 0
        beams = new_beams
        print(new_beams)

    print(sum(new_beams))


if __name__ == "__main__":
    part2(data)
