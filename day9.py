
# literally can't anymore need help

from z3 import *

grid = [list(line.strip()) for line in open("input.txt") if line.strip()]

R, C = len(grid), len(grid[0])

# U, R, D, L
dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]

connections = {
    '|': {0, 2},
    '-': {1, 3},
    'F': {1, 2},
    '7': {2, 3},
    'L': {0, 1},
    'J': {0, 3},
}

base_time = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

tiles = list(connections)


def calculate(board):
    total = 0

    for r in range(R):
        for c in range(C):
            t = board[r][c]

            if t in base_time:
                total += base_time[t] * (1 + r + 1000 * c)

    return total


def print_board(board):
    for row in board:
        print(''.join(row))


# ==================================================
# PART 1: Deduce as many tiles as possible
# ==================================================

def part1():
    # Every damaged tile initially has six possibilities.
    domains = {}

    for r in range(R):
        for c in range(C):
            t = grid[r][c]

            if t == '.':
                domains[r, c] = set(tiles)

            elif t in connections:
                domains[r, c] = {t}

    changed = True

    while changed:
        changed = False

        for (r, c), domain in list(domains.items()):
            valid = set()

            for t in domain:
                possible = True

                for d, (dr, dc) in enumerate(dirs):
                    nr, nc = r + dr, c + dc
                    connects = d in connections[t]

                    # Cannot connect outside the board
                    if not (0 <= nr < R and 0 <= nc < C):
                        if connects:
                            possible = False
                            break
                        continue

                    neighbor = grid[nr][nc]

                    # Cannot connect to an obstruction
                    if neighbor == '#':
                        if connects:
                            possible = False
                            break
                        continue

                    opposite = (d + 2) % 4

                    # Neighbor must be able to reciprocate
                    neighbor_domain = domains[nr, nc]

                    supported = any(
                        (opposite in connections[nt]) == connects
                        for nt in neighbor_domain
                    )

                    if not supported:
                        possible = False
                        break

                if possible:
                    valid.add(t)

            if valid != domain:
                domains[r, c] = valid
                changed = True

    # Build partially repaired board
    board = [row[:] for row in grid]

    for (r, c), domain in domains.items():
        if len(domain) == 1:
            board[r][c] = next(iter(domain))

    return board, domains


# ==================================================
# PART 2: Find one giant closed loop
# ==================================================

def part2(domains):
    cells = [
        (r, c)
        for r in range(R)
        for c in range(C)
        if grid[r][c] != '#'
    ]

    N = len(cells)
    cell_set = set(cells)

    S = Solver()

    # Boolean variable for each possible tile
    x = {}

    for r, c in cells:
        for t in tiles:
            x[r, c, t] = Bool(f"x_{r}_{c}_{t}")

        S.add(
            Sum([
                If(x[r, c, t], 1, 0)
                for t in tiles
            ]) == 1
        )

        # Keep original undamaged tiles fixed
        if grid[r][c] in connections:
            for t in tiles:
                S.add(x[r, c, t] == (t == grid[r][c]))

        # Keep all Part 1 deductions
        elif len(domains[r, c]) == 1:
            known = next(iter(domains[r, c]))

            for t in tiles:
                S.add(x[r, c, t] == (t == known))

    # --------------------------------------------------
    # Build reciprocal connections between neighbors
    # --------------------------------------------------

    edges = {}

    for r, c in cells:
        for d in [1, 2]:
            dr, dc = dirs[d]
            nr, nc = r + dr, c + dc

            if (nr, nc) not in cell_set:
                continue

            edge = Bool(f"e_{r}_{c}_{nr}_{nc}")
            edges[((r, c), (nr, nc))] = edge

            opposite = (d + 2) % 4

            terms = []

            for a in tiles:
                for b in tiles:
                    if (
                        d in connections[a]
                        and opposite in connections[b]
                    ):
                        terms.append(
                            And(
                                x[r, c, a],
                                x[nr, nc, b]
                            )
                        )

            S.add(edge == Or(terms))

    def get_edge(u, v):
        if (u, v) in edges:
            return edges[u, v]
        return edges[v, u]

    # --------------------------------------------------
    # Each trace has exactly two connections
    # --------------------------------------------------

    for r, c in cells:
        adjacent = []

        for dr, dc in dirs:
            nr, nc = r + dr, c + dc

            if (nr, nc) in cell_set:
                adjacent.append(
                    get_edge((r, c), (nr, nc))
                )

        S.add(
            Sum([If(e, 1, 0) for e in adjacent]) == 2
        )

    # --------------------------------------------------
    # Network flow: enforce ONE connected component
    # --------------------------------------------------

    root = cells[0]

    flow = {}

    for (u, v), edge in edges.items():
        flow[u, v] = Int(f"flow_{u}_{v}")
        flow[v, u] = Int(f"flow_{v}_{u}")

        for a, b in [(u, v), (v, u)]:
            S.add(flow[a, b] >= 0)
            S.add(
                flow[a, b] <= (N - 1) * If(edge, 1, 0)
            )

    for cell in cells:
        incoming = []
        outgoing = []

        for (u, v), edge in edges.items():
            if v == cell:
                incoming.append(flow[u, v])
                outgoing.append(flow[v, u])

            elif u == cell:
                incoming.append(flow[v, u])
                outgoing.append(flow[u, v])

        if cell == root:
            S.add(
                Sum(outgoing) - Sum(incoming) == N - 1
            )
        else:
            S.add(
                Sum(incoming) - Sum(outgoing) == 1
            )

    # --------------------------------------------------
    # Solve
    # --------------------------------------------------

    result = S.check()

    if result != sat:
        print("Part 2: No solution found!")
        return None

    model = S.model()

    board = []

    for r in range(R):
        row = []

        for c in range(C):
            if grid[r][c] == '#':
                row.append('#')
                continue

            for t in tiles:
                if is_true(model.eval(x[r, c, t])):
                    row.append(t)
                    break

        board.append(row)

    return board


# ==================================================
# RUN BOTH PARTS
# ==================================================

# Part 1
board1, domains = part1()

print("========== PART 1 ==========")
print_board(board1)

answer1 = calculate(board1)
print("Part 1 answer:", answer1)

# Part 2
board2 = part2(domains)

if board2 is not None:
    print()
    print("========== PART 2 ==========")
    print_board(board2)

    answer2 = calculate(board2)
    print("Part 2 answer:", answer2)
