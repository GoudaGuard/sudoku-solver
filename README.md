# AI Sudoku Solver

A high-performance Sudoku solver implemented in Python, utilizing Constraint Satisfaction Problem (CSP) techniques and heuristic-driven backtracking search.

## Features

- **Backtracking Search:** Efficiently explores the search space to find valid Sudoku solutions.
- **Variable Selection Heuristics:**
  - **Minimum Remaining Value (MRV):** Selects the variable with the fewest remaining legal values.
  - **MRV with Degree Heuristic (MAD):** Tie-breaking for MRV using the variable involved in the largest number of constraints.
- **Value Ordering Heuristic:**
  - **Least Constraining Value (LCV):** Prefers values that rule out the fewest choices for neighboring variables.
- **Consistency Checks & Propagation:**
  - **Forward Checking (FC):** Prunes the search space by tracking remaining legal values for unassigned variables.
  - **Norvig's Check:** Advanced constraint propagation inspired by Peter Norvig's Sudoku solver.
- **Sudoku Generator:** Includes a utility to generate new Sudoku puzzles of varying difficulty.

## Installation

```bash
git clone https://github.com/goudaguard/Sudoku_Student.git
cd Sudoku_Student
```

## Usage

Run the solver using the `Main.py` script:

```bash
python src/Main.py [Heuristics] [PuzzleFile]
```

### Options

- `MRV`: Minimum Remaining Value
- `MAD`: MRV with Tie Breaker
- `LCV`: Least Constraining Value
- `FC`: Forward Checking
- `NOR`: Norvig's Check

### Example

```bash
python src/Main.py MRV LCV FC puzzles/easy_test_0.txt
```

## Project Structure

- `src/`: Core solver implementation and CSP logic.
- `puzzles/`: A collection of test puzzles (Easy, Medium, Hard, Expert).
- `generator/`: Sudoku board generation utility.

## License

This project is licensed under the MIT License.
