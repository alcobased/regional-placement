import sys
import time
import os

# Set recursion limit higher for large N (8x8 is N=8)
sys.setrecursionlimit(2000)


def load_board_regions(filepath):
    """
    Loads the region map from a text file and extracts the grid size (N)
    and the set of unique regions.
    """
    if not os.path.exists(filepath):
        print(f"Error: Board setup file not found at {filepath}")
        return None, 0, set()

    try:
        with open(filepath, 'r') as f:
            lines = [line.strip() for line in f if line.strip()
                     and not line.strip().startswith('#')]
    except Exception as e:
        print(f"Error reading board file: {e}")
        return None, 0, set()

    region_map = []
    unique_regions = set()

    for line in lines:
        row_regions = list(line)
        region_map.append(row_regions)
        unique_regions.update(row_regions)

    N = len(region_map)
    if N == 0 or any(len(row) != N for row in region_map):
        print("Error: Board must be a square (N x N) and not empty.")
        return None, 0, set()

    if len(unique_regions) != N:
        print(
            f"Error: Found {len(unique_regions)} regions, but expected {N}. Please correct {filepath}.")
        return None, 0, set()

    return region_map, N, unique_regions


def solve_regional_queens(N, region_map, unique_regions, verbose=False):
    """
    Solves the puzzle using recursive backtracking.
    """
    solutions = []
    solution_board = [-1] * N
    placed_regions = set()

    def print_current_state(current_row):
        """Helper function to print the board state."""
        print(
            f"\n--- Trying placement in Row {current_row} (Depth {current_row+1}/{N}) ---")
        for r in range(N):
            row_output = []
            for c in range(N):
                if solution_board[r] == c:
                    row_output.append("[T]")  # Queen placed
                elif r == current_row:
                    row_output.append("...")  # Current row being processed
                else:
                    # Show region letter
                    row_output.append(f" {region_map[r][c].lower()} ")
            print(" ".join(row_output))
        print(f"Regions Placed: {sorted(list(placed_regions))}")

    def is_safe(row, col):
        """
        Checks the combined Rook (Column) and King (8-way adjacency) constraints.
        The long-distance diagonal attack is explicitly ignored.
        """
        for prev_row in range(row):
            prev_col = solution_board[prev_row]

            # Distance in rows and columns
            row_diff = abs(prev_row - row)
            col_diff = abs(prev_col - col)

            # 1. Rook Constraint (Column Attack)
            if prev_col == col:
                return False

            # 2. King Constraint (Immediate 8-Way Adjacency)
            # Two cells are adjacent if their max distance in any coordinate is 1.
            # Since row_diff >= 1, we only check if row_diff = 1 and col_diff <= 1.
            if row_diff == 1 and col_diff <= 1:
                return False

        return True

    def backtrack(row):
        """Recursive backtracking function."""
        if row == N:
            solutions.append(list(solution_board))
            return

        for col in range(N):
            current_region = region_map[row][col]

            # Constraint 1: Safety (Rook + King)
            if not is_safe(row, col):
                continue

            # Constraint 2: Regional Uniqueness (Only one Queen per region)
            if current_region in placed_regions:
                continue

            # Try placing the Queen (Triangle)
            solution_board[row] = col
            placed_regions.add(current_region)

            if verbose:
                print_current_state(row)

            # Recurse to the next row
            backtrack(row + 1)

            # Backtrack: Undo the move and state changes
            solution_board[row] = -1
            placed_regions.remove(current_region)

    backtrack(0)
    return solutions


def visualize_solution(N, solution, region_map):
    """Prints the solved board and the final diagonal count."""
    if not solution:
        print("\nNo solution found for this region map.")
        print("The constraints (Rook+King safety + Regional limits) are extremely strict.")
        print("Please verify your board_setup.txt against the puzzle image.")
        return

    print(f"\nFound {len(solution)} unique solution(s).")

    sol = solution[0]

    print(f"\n--- FINAL Solution --- (Coordinates: Row: 0-7, Col: 0-7)")

    # Calculate the number of Queens on the main diagonals
    diagonal_count = 0

    for r in range(N):
        row_output = []
        for c in range(N):
            # Check for main diagonal (r == c) or anti-diagonal (r + c == N - 1)
            is_diagonal = (r == c) or (r + c == N - 1)

            if sol[r] == c:
                # Found the Queen (Triangle)
                row_output.append("T")
                if is_diagonal:
                    diagonal_count += 1
            else:
                row_output.append(region_map[r][c].lower())

        print(" ".join(row_output))

    print(f"\nTriangles on Main Diagonals: {diagonal_count}")
    print("Note: The original puzzle requires this count as the final answer.")


if __name__ == "__main__":
    BOARD_FILE = "board_setup.txt"
    # Set VERBOSE to True for debugging the backtracking path.
    VERBOSE = False

    region_map, N, unique_regions = load_board_regions(BOARD_FILE)

    if region_map and N > 0 and len(unique_regions) == N:
        print(f"Solving an {N}x{N} grid with {len(unique_regions)} regions...")
        print(f"Required Regions: {sorted(list(unique_regions))}")

        start_time = time.time()
        solutions = solve_regional_queens(
            N, region_map, unique_regions, verbose=VERBOSE)
        end_time = time.time()

        print(f"\nTime taken: {end_time - start_time:.4f} seconds.")
        visualize_solution(N, solutions, region_map)

    elif region_map and N > 0:
        print("Solver was not run due to mismatch between grid size and region count.")
