WAYPOINT_PATTERN = ("r", "o", "y", "g", "b", "v")
last_char = "r"
distance = 0

with open("input.txt", "r") as infile, open("longest.txt", "w") as outfile:
    counts = {char: 0 for char in WAYPOINT_PATTERN}
    for char in infile.readline().strip("\n"):
        counts[char] += 1
    print(counts)

    output = ""
    output += "r" * counts["r"]  # Always start with "r"

    # The next highest distance will always be the character before the current one,
    # so we reverse WAYPOINT_PATTERN and fill up from there
    # (e.g. from "b", the distance to "g" will always be highest)
    for index, char in enumerate(WAYPOINT_PATTERN[1:][::-1]):
        output += char * counts[char]

    outfile.writelines([output])

with open("longest.txt", "r") as file:
    for char in file.readline().strip("\n"):
        last_char_index = WAYPOINT_PATTERN.index(last_char)
        current_char_index = WAYPOINT_PATTERN.index(char)

        # Edge-case scenario: if the character immediately following the first is the same,
        # we need to loop around anyway (adding the total length of one pattern)
        if last_char_index == current_char_index:
            distance += len(WAYPOINT_PATTERN)
            continue

        if distance == 0:
            distance += WAYPOINT_PATTERN.index(char)
        else:
            if last_char_index > current_char_index:
                remaining = len(WAYPOINT_PATTERN) - last_char_index
                additional = current_char_index
            else:
                remaining = 0
                additional = current_char_index - last_char_index

            distance += remaining + additional
        last_char = char

print(f"Part Two: {distance}")
