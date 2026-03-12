from heapq import heappush, heappop

# ANSI COLOR CODES
RED = "\033[91m"
GREEN = "\033[92m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
RESET = "\033[0m"
BOLD = "\033[1m"

def color_piece(p):
    if p == "R":
        return RED + "R" + RESET
    if p == "G":
        return GREEN + "G" + RESET
    if p == "B":
        return BLUE + "B" + RESET
    return p  # boşluk


def print_matrix(matrix):
    for row in matrix:
        out = "["
        for i, c in enumerate(row):
            out += "'" + color_piece(c) + "'"
            if i < 2:
                out += ", "
        out += "]"
        print(" ", out)
    print()

def hamming(state, goal): #Requirement 3.1
    h = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != goal[i][j] and state[i][j] != " ":
                h += 1
    return h

def generate_states(board, piece): #Requirement 2
    (x, y) = find_piece(board, piece)
    next_states = []

    for dx, dy in moves:
        nx = x + dx
        ny = y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            if board[nx][ny] != " ":
                continue
            nb = [r[:] for r in board]
            nb[x][y] = " "
            nb[nx][ny] = piece
            next_states.append(nb)

    return next_states


# A*
def astar(initial, goal): #Requirement 3.2

    fringe = []
    visited = set()
    parent = {}

    start_key = str(initial) + "_turn0"
    parent[start_key] = None

    heappush(fringe, (hamming(initial, goal), 0, initial, 0))

    step = 0
    while fringe and step <=10: #Requirement 5.1
        f, g, state, turn = heappop(fringe)

        state_key = str(state) + f"_turn{turn}"
        if state_key in visited:
            continue
        visited.add(state_key)

        # GOAL
        if state == goal: #Requirement 6.1
            print(YELLOW + BOLD + "Goal Reached!" + RESET)
            print("Final Chosen State:")
            print_matrix(state)
            print("   g =", g, " h =", hamming(state, goal), " f =", f)

            print_solution_path(parent, state_key)
            return True

        print("-" * 40)
        print(f"Step {step}, Player = {['R','G','B'][turn]}")
        print(BOLD + YELLOW + "Chosen State (POP):" + RESET) #Requirement 6.2
        print_matrix(state)

        piece = ["R", "G", "B"][turn] #Requirement 4
        children = generate_states(state, piece)

        print(MAGENTA + "Alternatives:" + RESET) #Requirement 6.3
        for child in children:
            h = hamming(child, goal)
            g2 = g + 1
            f2 = g2 + h
            next_t = (turn + 1) % 3

            print("Alternative:")
            print_matrix(child)
            print("   g =", g2, " h =", h, " f =", f2,
                  " next_player =", ['R','G','B'][next_t])
            print("-" * 20)

            child_key = str(child) + f"_turn{next_t}"
            if child_key not in parent:
                parent[child_key] = state_key

            heappush(fringe, (f2, g2, child, next_t))

        step += 1

    print("There is no solution in 10 turns.") #Requirement 5.2
    return False

def print_solution_path(parent, goal_key):
    print(BOLD + GREEN + "\nSolution Path:" + RESET)

    path = []
    cur = goal_key
    while cur is not None:
        path.append(cur)
        cur = parent[cur]

    path.reverse()

    for i, k in enumerate(path):
        print(BOLD + f"\nStep {i}:" + RESET)
        board = eval(k.split("_turn")[0])
        print_matrix(board)

def read_board(name): #Requirement 1
    
    print(BOLD + f"Enter {name} board (ex: R..):" + RESET)
    board = []
    for _ in range(3):
        line = input().strip()
        line = line.ljust(3, '.')
        row = []
        for ch in line:
            if ch in ["R", "G", "B"]:
                row.append(ch)
            else:
                row.append(" ") 

        board.append(row)

    return board


def print_board(title, board):
    print(title)
    print_matrix(board)

def find_piece(board, piece):
    for i in range(3):
        for j in range(3):
            if board[i][j] == piece:
                return (i, j)
    return None

moves = [
    (-1,0),(1,0),(0,-1),(0,1),
    (-1,-1),(-1,1),(1,-1),(1,1)
]

# USER INPUT
initial_board = read_board("Initial")
goal_board    = read_board("Goal")

print_board("Initial Board:", initial_board)
print_board("Goal Board:", goal_board)
print("Starting A* Search\n")

astar(initial_board, goal_board)
