BASE_TIMES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
DIRECTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
OPPOSITE = {"U": "D", "D": "U", "L": "R", "R": "L"}
CONNECTIONS = {"|": ["U", "D"], "-": ["L", "R"], "F": ["D", "R"], "7": ["D", "L"], "L": ["U", "R"], "J": ["U", "L"]}


def load_grid(filename):
    grid = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            cleaned = line.strip()
            if cleaned != "":
                grid.append(list(cleaned))
    return grid


def can_shape_fit(shape, forced, forbidden):
    conns = CONNECTIONS[shape]

    # Every forced direction must be in this shape's connections
    for direction in forced:
        if direction not in conns:
            return False

    # No forbidden direction can be in this shape's connections
    for direction in forbidden:
        if direction in conns:
            return False

    return True


def deduce_traces(grid):
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    changed = True
    while changed:
        changed = False

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] != ".":
                    continue

                forced = []
                forbidden = []

                for direction, (dr, dc) in DIRECTIONS.items():
                    nr = r + dr
                    nc = c + dc

                    # Outside the board means no connection is possible there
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
                for shape in CONNECTIONS:
                    if can_shape_fit(shape, forced, forbidden):
                        matches.append(shape)

               
                if len(matches) == 1:
                    grid[r][c] = matches[0]
                    changed = True


def calculate_print_time(grid):
    total_time = 0
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    for r in range(rows):
        for c in range(cols):
            tile = grid[r][c]
            if tile in BASE_TIMES:
                position_factor = 1 + r + 1000 * c
                total_time += BASE_TIMES[tile] * position_factor

    return total_time


def main():
    grid = load_grid("input.txt")
    deduce_traces(grid)
    answer = calculate_print_time(grid)
    print("Total print time (microseconds): {}".format(answer))


if __name__ == "__main__":
    main()
