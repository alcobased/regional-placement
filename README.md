# **Regional Guard Placement Solver**

This repository contains a Python script (puzzle_solver.py) that solves a unique logic puzzle combining elements of the classic N-Queens problem with strict regional and adjacency constraints.  
The puzzle requires placing exactly **N** triangles (or "Queens") on an **N x N** grid (typically 8x8) such that all rules are satisfied.

## **🧩 Puzzle Rules**

The solver is designed to find positions for the triangles (T) that satisfy the following four rules simultaneously:

1. **Row and Column Constraint (Rook Move):** There must be exactly one triangle in every row and every column.
2. **Regional Constraint:** The board is divided into **N unique regions**. There must be exactly one triangle in each region.
3. **No-Adjacency Constraint (King Move):** No two triangles can be placed in cells that are immediately adjacent to each other (i.e., they cannot occupy any of the 8 surrounding squares). This includes horizontal, vertical, and diagonal adjacency.
4. **Goal:** The final output of the script is the count of triangles that land on either of the two main diagonals (top-left to bottom-right, or top-right to bottom-left).

## **🚀 How to Run the Solver**

### **Prerequisites**

You only need Python (version 3.6+) installed.

### **Execution**

1. Ensure both puzzle_solver.py and board_setup.txt are in the same directory.
2. Run the script from your terminal:  
   python puzzle_solver.py

The script will load the configuration, run the backtracking algorithm, and print the found solution(s) and the final diagonal count.

## **⚙️ Board Configuration**

The layout of the regions for the specific puzzle instance is defined in the board_setup.txt file.

### **board_setup.txt Format**

- The board must be an $N \\times N$ square grid (e.g., $8 \\times 8$).
- There must be exactly **N unique uppercase characters** defined in the grid, representing the $N$ regions (e.g., A, B, C, D, E, F, G, H for an $8 \\times 8$ puzzle).
- Lines starting with \# are ignored as comments.

**Example board_setup.txt (8x8):**  
\# This is an example 8x8 region map

```
AABBBCCB
ABBBBBBB
AAAAADDB
AAAADDDB
EEFADDDD
GGFFFDDD
GGGFGGDD
GHGGGDDD
```

### **Debugging (Verbose Mode)**

To trace the solver's internal decision process and debug why certain cells are skipped:

1. Open puzzle_solver.py.
2. Change VERBOSE \= False to VERBOSE \= True inside the if \_\_name\_\_ \== "\_\_main\_\_": block.
3. Re-run the script. It will print the board state every time a triangle is successfully placed in a new row.

## **📝 Script Details**

| Function           | Purpose                                                                                                                                 |
| :----------------- | :-------------------------------------------------------------------------------------------------------------------------------------- |
| load_board_regions | Reads board_setup.txt, validates the $N \\times N$ grid size, and ensures the number of unique regions equals $N$.                      |
| is_safe            | Implements the **Rook** (column check) and **King** (immediate 8-way adjacency) safety constraints against previously placed triangles. |
| backtrack          | The core recursive function that iterates through possible column placements, checking regional and safety constraints.                 |
| visualize_solution | Prints the final solved grid and calculates the required final answer: the count of triangles on the main and anti-diagonals.           |

The script is highly optimized for the exact constraints of this puzzle. If the solver fails to find a solution, the board_setup.txt file (the regional map) is the most likely error source.
