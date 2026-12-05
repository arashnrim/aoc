trees = []
count = 0

with open("input.txt", "r") as file:
    lines = file.readlines()
    rows, cols = len(lines[0].strip()), len(lines)
    assert rows == cols, "Number of rows and columns are not equal"

    for line in lines:
        # grid.append([1 if char == "#" else 0 for char in line.strip()])
        trees.append([index for index, char in enumerate(line) if char == "#"])

# Performs a look by calculating distance between trees
# tree1....tree2
# |            |
# |            |
# tree3....tree4
for row in range(len(trees)):
    if len(trees[row]) == 0:
        continue

    for tree1_index in range(len(trees[row])):
        tree1_col = trees[row][tree1_index]
        for tree2_index in range(tree1_index + 1, len(trees[row])):
            tree2_col = trees[row][tree2_index]
            distance = tree2_col - tree1_col

            try:
                square_row = trees[row + distance]
                tree3_exists = tree1_col in square_row
                tree4_exists = tree2_col in square_row

                if tree3_exists and tree4_exists:
                    count += 1
            except IndexError:
                break

print(f"Part One: {count}")
