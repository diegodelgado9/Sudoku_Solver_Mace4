# 🧩 First-Order Logic Sudoku Solver (Mace4)

A 9x9 Sudoku solver modeled in **First-Order Logic (FOL)** using **Mace4** (from the Prover9/Mace4 suite), paired with a Python script to parse and display the resulting board.

---

## 📁 Repository Structure

```text
Sudoku_Solver_Mace4/
├── sudoku.in           # First-Order Logic axioms, 3x3 regions, and initial clues
├── mostrar_sudoku.py   # Python script to parse Mace4 output and print the 9x9 grid
└── README.md
```

---

## 🧠 How It Works

1. **Logical Modeling (`sudoku.in`):**
   - Sets a finite domain of size 9 (`0` through `8`).
   - Defines two predicates: `Celda(x, y, v)` (cell at row `x`, column `y` has value `v`) and `Region(x, y, r)` (cell `(x, y)` belongs to 3x3 block `r`).
   - Encodes the four standard Sudoku constraints using universal and existential quantifiers:
     - Every cell contains exactly one value.
     - Every value appears exactly once per row.
     - Every value appears exactly once per column.
     - Every value appears exactly once per 3x3 region.
   - Specifies the initial puzzle clues as ground facts (0-indexed).

2. **Model Finding (`Mace4`):**
   - Searches for a finite model satisfying all assumptions and outputs the Skolem function `f1(_, _)` representing the value assigned to each `(x, y)` cell.

3. **Visualization (`mostrar_sudoku.py`):**
   - Extracts the 81 values of `f1(_, _)` from `sudoku.out`, shifts them from `0–8` to `1–9`, and prints the formatted 9x9 Sudoku board.

---

## 🛠️ Prerequisites

- **Mace4** (part of the [Prover9/Mace4 (LADR)](https://www.cs.unm.edu/~mccune/prover9/) suite)
- **Python 3**

### On Ubuntu 22.04 or earlier
```bash
sudo apt update
sudo apt install prover9 python3
```

### On Ubuntu 24.04+ (build from source)
Since `prover9` is no longer available in the default Ubuntu 24.04 repositories, install it from source:

```bash
wget [https://www.cs.unm.edu/~mccune/prover9/download/LADR-2009-11A.tar.gz](https://www.cs.unm.edu/~mccune/prover9/download/LADR-2009-11A.tar.gz)
tar -xzf LADR-2009-11A.tar.gz && cd LADR-2009-11A
make all
sudo cp bin/mace4 /usr/local/bin/
```
*(If compilation fails with a `multiple definition` error on newer GCC versions, run `make clean && make all CFLAGS="-O -fcommon"` instead.)*

---

## ▶️ Usage

1. Run **Mace4** on `sudoku.in` and redirect the output to `sudoku.out`:

```bash
mace4 -f sudoku.in > sudoku.out
```

2. Display the solved Sudoku grid in the terminal:

```bash
python3 mostrar_sudoku.py
```

### Example Output

```text
5 3 4 | 8 6 9 | 1 2 7
1 8 2 | 5 4 7 | 3 6 9
9 6 7 | 2 3 1 | 8 4 5
---------------------
6 4 9 | 1 8 2 | 5 7 3
3 1 5 | 4 7 6 | 2 9 8
2 7 8 | 9 5 3 | 4 1 6
---------------------
4 9 6 | 3 1 5 | 7 8 2
8 2 3 | 7 9 4 | 6 5 1
7 5 1 | 6 2 8 | 9 3 4
```

To solve a different Sudoku, edit the initial `Celda(row, col, value).` clues at the bottom of `sudoku.in` (remembering that rows, columns, and values are 0-indexed from `0` to `8`) and re-run the two commands above.

---

## ✒️ Authors

- **Diego Delgado Pérez** ([@diegodelgado9](https://github.com/diegodelgado9))
- **Nicolás David Manjarrés Weninger** ([@Nicolssxn](https://github.com/Nicolssxn))
- **Course:** Logic and Discrete Methods — University of Granada (UGR)
