import sys

def possible_numbers(sudoku_grid, row_number, column_number):
    """
    Calculates all valid numbers for a specific cell based on sudoku constraints

    :param sudoku_grid: the 9x9 Sudoku board
    :param row_number: the target row index
    :param column_number: the target column index
    :return: A list of all valid numbers for a specific cell based on sudoku constraints
    """
    possible_numbers_list = []

    # Iterate through all digits from 1 to 9
    for number in range(1, 10):
        # Constraint 1: Check if the number exists in the target row
        if number not in sudoku_grid[row_number]:
            # Constraint 2: Check if the number exists in the target column
            not_in_column = True
            for row in range(9):
                if sudoku_grid[row][column_number] == number:
                    not_in_column = False
                    break

            if not_in_column:
                # Constraint 3: Check if the number exists in the 3x3 subgrid
                box_start_row = row_number // 3 * 3
                box_start_col = column_number // 3 * 3
                in_box = False

                for x in range(3):
                    for y in range(3):
                        if sudoku_grid[box_start_row + x][box_start_col + y] == number:
                            in_box = True
                            break

                if not in_box:
                    if number not in possible_numbers_list:
                        possible_numbers_list.append(number)

    return possible_numbers_list

def is_solved(sudoku_grid):
    """
    Checks if the sudoku grid is fully completed
    :param sudoku_grid: the 9x9 Sudoku board
    :return: True if the sudoku grid has no empty cells left, False otherwise
    """
    solved = True
    for row in range(9):
        if 0 in sudoku_grid[row]:
            solved = False

    return solved

def solve(sudoku_grid):
    """
    Solves the Sudoku grid deductively using the Naked Single technique.
    Logs each decision state step-by-step into a formatted string.

    :param sudoku_grid: the 9x9 Sudoku board
    :return: String with each decision state step-by-step
    """
    s = ""
    step = 0
    while not is_solved(sudoku_grid):
        look_from_the_start_again = False
        for row in range(9):
            for col in range(9):
                if sudoku_grid[row][col] == 0 and len(possible_numbers(sudoku_grid, row, col)) == 1:
                    sudoku_grid[row][col] = possible_numbers(sudoku_grid, row, col)[0]
                    step += 1
                    s += "------------------\n"
                    s += "Step {} - {} @ R{}C{}\n".format(step, sudoku_grid[row][col], row + 1, col + 1)
                    s += "------------------\n"
                    for line in sudoku_grid:
                        ss = ''
                        for a in line:
                            ss += str(a) + ' '
                        s += ss.rstrip() + "\n"
                    look_from_the_start_again = True
                    break
            if look_from_the_start_again:
                break
    return s

def main():
    input_file = open(sys.argv[1], "r")
    sudoku_grid = []
    for line in input_file:
        row = [int(num) for num in line.strip().split(",")]
        sudoku_grid.append(row)
    input_file.close()

    # Execute the solver
    output = solve(sudoku_grid)

    output_file = open(sys.argv[2], "w")
    output_file.write(output)
    output_file.write("------------------")
    output_file.flush()
    output_file.close()

if __name__ == "__main__":
    main()