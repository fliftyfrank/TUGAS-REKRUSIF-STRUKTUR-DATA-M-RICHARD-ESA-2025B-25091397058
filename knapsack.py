def knapsack_recursive(items, target, index, current_items, solutions):
    if target == 0:
        solutions.append(list(current_items))
        return
    if index >= len(items) or target < 0:
        return

    # Ambil item ke-index
    current_items.append(items[index])
    knapsack_recursive(items, target - items[index], index + 1, current_items, solutions)
    current_items.pop()

    # Tidak ambil item ke-index
    knapsack_recursive(items, target, index + 1, current_items, solutions)

def main():
    print("=== Masalah Knapsack Rekursif ===\n")

    n = int(input("Masukkan jumlah barang: "))
    items = []
    for i in range(n):
        w = int(input(f"  Masukkan berat barang ke-{i + 1}: "))
        items.append(w)

    target = int(input("Masukkan berat target knapsack: "))

    print(f"\nBarang: {items}")
    print(f"Target berat: {target}")
    print("\nMencari kombinasi...\n")

    solutions = []
    knapsack_recursive(items, target, 0, [], solutions)

    if solutions:
        print(f"Ditemukan {len(solutions)} kombinasi:")
        for idx, sol in enumerate(solutions):
            print(f"  Kombinasi {idx + 1}: {sol} => total = {sum(sol)}")
    else:
        print("Tidak ada kombinasi yang memenuhi berat target.")

if __name__ == "__main__":
    main()
  
