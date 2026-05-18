def is_valid(x, y, board, n):
    return 0 <= x < n and 0 <= y < n and board[x][y] == -1

def solve_knights_tour(board, x, y, move_num, n):
    if move_num == n * n:
        return True

    # 8 kemungkinan gerakan kuda
    move_x = [2, 1, -1, -2, -2, -1,  1,  2]
    move_y = [1, 2,  2,  1, -1, -2, -2, -1]

    for i in range(8):
        next_x = x + move_x[i]
        next_y = y + move_y[i]
        if is_valid(next_x, next_y, board, n):
            board[next_x][next_y] = move_num
            if solve_knights_tour(board, next_x, next_y, move_num + 1, n):
                return True
            board[next_x][next_y] = -1  # backtrack

    return False

def print_board(board, n):
    for row in board:
        print(' '.join(f'{val:3}' for val in row))
    print()

def main():
    n = int(input("Masukkan ukuran papan (n): "))
    start_x = int(input("Masukkan posisi awal baris kuda (0 s/d {}): ".format(n - 1)))
    start_y = int(input("Masukkan posisi awal kolom kuda (0 s/d {}): ".format(n - 1)))

    board = [[-1 for _ in range(n)] for _ in range(n)]
    board[start_x][start_y] = 0

    print("\nMencari solusi Knight's Tour...")

    if solve_knights_tour(board, start_x, start_y, 1, n):
        print("Solusi ditemukan!\n")
        print("Papan (angka = urutan langkah kuda):")
        print_board(board, n)

        print("Daftar langkah kuda:")
        steps = [None] * (n * n)
        for i in range(n):
            for j in range(n):
                steps[board[i][j]] = (i, j)
        for idx, pos in enumerate(steps):
            print(f"Langkah {idx + 1}: baris {pos[0]}, kolom {pos[1]}")
    else:
        print("Tidak ada solusi dari posisi tersebut.")

if __name__ == "__main__":
    main()
  
