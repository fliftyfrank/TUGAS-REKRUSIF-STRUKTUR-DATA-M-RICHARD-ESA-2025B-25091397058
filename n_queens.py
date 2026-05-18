def is_safe(board, row, col, n):
    # Cek kolom
    for i in range(row):
        if board[i][col] == 'Q':
            return False
    # Cek diagonal kiri atas
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j -= 1
    # Cek diagonal kanan atas
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 'Q':
            return False
        i -= 1
        j += 1
    return True

def solve_nqueens(board, row, n, solutions):
    if row == n:
        solution = []
        for r in board:
            solution.append(' '.join(r))
        solutions.append(solution)
        return

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 'Q'
            solve_nqueens(board, row + 1, n, solutions)
            board[row][col] = '.'

def print_board(solution):
    for row in solution:
        print(row)
    print()

def main():
    n = int(input("Masukkan ukuran papan (n): "))
    board = [['.' for _ in range(n)] for _ in range(n)]
    solutions = []
    solve_nqueens(board, 0, n, solutions)

    if solutions:
        print(f"\nDitemukan {len(solutions)} solusi untuk {n}-Queens:\n")
        for idx, sol in enumerate(solutions):
            print(f"Solusi {idx + 1}:")
            print_board(sol)
    else:
        print("Tidak ada solusi.")

if __name__ == "__main__":
    main()
