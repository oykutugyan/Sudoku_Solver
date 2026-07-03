# Sudoku Solver

## About the Code ('sudoku_solver.py')

This is a Python-based Sudoku solver that utilizes **Naked Single technique** to solve standard 9x9 Sudoku puzzles step-by-step and logs the solution process. It has **rule-based elimination**, **step-by-step logging** and **file I/O** support.
The algorithm scans the sudoku grid to find the empty cells and calculates the possible valid numbers. If a cell has **exactly one candidate**, the algorithm fills that cell, logs the state, and restarts the scanning process until the sudoku is solved.

---

## About the Data

### Input File ('data/example_input.txt')
- A sample sudoku for testing, you can change the sudoku example for different tests.

### Output File ('data/output.txt')
- Solution to the sample example input, may change with different inputs that will be overwritten.
- It will contain a structured log of each step.

---

## Execution

Run the script via command line by passing the input file path and the desired output file path as arguments:
```bash
python sudoku_solver.py data/example_input.txt data/output.txt
```