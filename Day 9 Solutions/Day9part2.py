BASE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
CONNECTIONS = {"|": ["U", "D"], "-": ["L", "R"], "F": ["D", "R"], "7": ["D", "L"], "L": ["U", "R"], "J": ["U", "L"]}

def load_grid(filename):
    grid = []
    with open(filename, "r") as file:
        for line in file:
            cleaned = line.strip()
            if cleaned != "":
                grid.append(list(cleaned))
    return grid

def get_valid_shapes(grid, r, c):
    rows = len(grid)
    cols = len(grid[0])
    forced = []
    forbidden = []
    for direction, (dr, dc) in DIRECTIONS.items():
        nr = r + dr
        nc = c + dc
        if nr < 0 or nr >= rows or nc < 0 or nc >= cols:
            forbidden.append(direction)
            continue
        neighbor = grid[nr][nc]
        if neighbor == "#":
            forbidden.append(direction)
        elif neighbor in CONNECTIONS:
            needed_side = OPPOSITE[direction]
            if needed_side in CONNECTIONS[neighbor]:
                forced.append(direction)
            else:
                forbidden.append(direction)
    matches = []
    for shape, conns in CONNECTIONS.items():
        valid = True
        for d in forced:
            if d not in conns:
                valid = False
                break
        for d in forbidden:
            if d in conns:
                valid = False
                break
        if valid:
            matches.append(shape)
    return matches


