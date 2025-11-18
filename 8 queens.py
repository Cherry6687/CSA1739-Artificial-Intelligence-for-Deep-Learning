# Simple 8-Puzzle Problem using BFS

from collections import deque

# Goal state
goal = "123456780"   # 0 = blank space

# Moves: up, down, left, right
moves = {
    0: [1, 3],          # index: possible swap positions
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4, 6],
    4: [1, 3, 5, 7],
    5: [2, 4, 8],
    6: [3, 7],
    7: [4, 6, 8],
    8: [5, 7]
}

def bfs(start):
    queue = deque([(start, "")])
    visited = set([start])

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path

        zero_pos = state.index("0")

        for move_pos in moves[zero_pos]:
            lst = list(state)
            lst[zero_pos], lst[move_pos] = lst[move_pos], lst[zero_pos]
            new_state = "".join(lst)

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + " -> " + new_state))

    return None


# ---------- INPUT ----------
start = input("Enter initial state (use 0 as blank, e.g., 125340678): ")

# ---------- RUN ----------
result = bfs(start)

# ---------- OUTPUT ----------
if result:
    print("\nSolution Path:")
    print(start + result)
else:
    print("No solution found!")
