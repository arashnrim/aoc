import math

inventory = {}

with open("input.txt", "r") as file:
    for line in file.readlines():
        line = int(line.strip("\n"))
        if line in inventory.keys():
            inventory[line] += 1
        else:
            inventory[line] = 1

inventory = dict(sorted(inventory.items(), key=lambda x: x[1], reverse=True))
partOneAnswer = math.prod(list(inventory.keys())[:3])
print(f"Part One: {partOneAnswer}")

partTwoAnswer = math.prod(list(inventory.keys())[-3:])
print(f"Part Two: {partTwoAnswer}")
