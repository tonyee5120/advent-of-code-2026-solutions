# Day 9, 3 more days for me to stop sweating, might be cooked (field trip)
BASE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
CONNECTIONS = {"|": ["U", "D"], "-": ["L", "R"], "F": ["D", "R"], "7": ["D", "L"], "L": ["U", "R"], "J": ["U", "L"]}

