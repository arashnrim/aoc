WAYPOINT_PATTERN = ("r", "o", "y", "g", "b", "v")
last_char = "r"
distance = 0

with open("input.txt", "r") as file:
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

print(f"Part One: {distance}")
