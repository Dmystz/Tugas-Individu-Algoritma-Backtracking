import time

N = 4
board = [[0]*N for _ in range(N)]
solutions = []

def print_board():
    for row in board:
        print(" ".join("Q" if x else "." for x in row))
    print("-" * 10)

def is_safe(row, col):
    for i in range(row):
        if board[i][col] == 1:
            return False

    i, j = row-1, col-1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    i, j = row-1, col+1
    while i >= 0 and j < N:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True

def solve(row):
    if row == N:
        print("\n✅ SOLUSI DITEMUKAN:")
        print_board()
        solutions.append([r[:] for r in board])
        return

    for col in range(N):
        print(f"Coba ({row},{col})")

        if is_safe(row, col):
            board[row][col] = 1
            print_board()
            time.sleep(0.3)

            solve(row + 1)

            # BACKTRACK
            board[row][col] = 0
            print(f"Backtrack ({row},{col})")
            print_board()
            time.sleep(0.3)

solve(0)

print(f"\nTotal solusi: {len(solutions)}")