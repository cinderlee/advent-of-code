# Day 4: Printing Department

INPUT_FILE_NAME = "./inputs/day04input.txt"
TEST_FILE_NAME = "./inputs/day04testinput.txt"

def parse_file(file_nm):
    '''
    Returns a list of drawn numbers and a list of bingo boards that are read from a file.
    '''
    file = open(file_nm, 'r')
    grid = []
    for line in file:
        row = []
        for elem in line.strip('\n'):
            row.append(elem)
        grid.append(row)
    file.close()
    return grid

def is_accessible_roll(grid, row, col):
    '''
    Returns whether a roll of paper (positioned at row, col) is accessible by a forklift.
    A roll of paper is accessible if there are fewer than 4 rolls of paper (@)
    in the eight adjacent positions.
    '''
    num_adjacent_rolls = 0
    for i in range(row - 1, row + 2):
        for j in range(col - 1, col + 2):
            if i < 0 or j < 0 or i >= len(grid) or j >= len(grid[0]):
                continue
            if i == row and j == col:
                continue
            if grid[i][j] == '@':
                num_adjacent_rolls += 1

    return num_adjacent_rolls < 4

def get_accessible_roll_coordinates(grid):
    '''
    Returns the positions of the rolls of paper that are accessible by a forklift
    '''
    coordinates = []
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if (grid[i][j] != '@'):
                continue
            if (is_accessible_roll(grid, i, j)):
                coordinates.append([i, j])
    return coordinates

def get_num_rolls_accessible(grid):
    '''
    Returns number of rolls of paper that are accessible by a forklift
    '''
    return len(get_accessible_roll_coordinates(grid))
    
def get_num_rolls_removed(grid):
    '''
    Returns number of rolls of paper that are removed by a forklift. Per round, a forklift
    removes the rolls of paper that are accessible, which then allows other rolls to be accessible.
    '''
    count = 0
    while True:
        coordinates = get_accessible_roll_coordinates(grid)
        if len(coordinates) == 0:
            break
        count += len(coordinates)
        for row, col in coordinates:
            grid[row][col] = '.'
    return count

def solve_part_one(grid):
    return get_num_rolls_accessible(grid)

def solve_part_two(grid):
    return get_num_rolls_removed(grid)

def main():
    test_grid = parse_file(TEST_FILE_NAME)
    assert(solve_part_one(test_grid) == 13)
    assert(solve_part_two(test_grid) == 43)

    grid = parse_file(INPUT_FILE_NAME)
    print('Part One:', solve_part_one(grid))
    print('Part Two:', solve_part_two(grid))

main()
