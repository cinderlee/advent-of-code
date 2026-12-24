# Day 6: Trash Compactor

INPUT_FILE_NAME = "./inputs/day06input.txt"
TEST_FILE_NAME = "./inputs/day06testinput.txt"

def parse_file(file_nm):
    '''
    Returns a list of math problems where each problem's numbers are arranged vertically.
    Bottom row is the operator per problem.
    Problems are separated by a full column of only spaces.
    '''
    math_problems = []

    file = open(file_nm)
    for line in file:
        arr = line.strip('\n').split()
        is_operation_row = '*' in line or '+' in line

        for index, elem in enumerate(arr):
            if len(math_problems) == index:
                math_problems.append([])

            math_problems[index].append(elem if is_operation_row else int(elem))
    file.close()

    return math_problems

def parse_file_part_two(file_nm):
    '''
    Returns a list of math problems where each problem's numbers are formed by 
    reading the most significant digit at the top of the column and least significant digit at the bottom.
    Bottom row is the operator per problem.
    Problems are separated by a full column of only spaces.
    '''
    math_problems = []

    operations = []
    number_strings = []

    file = open(file_nm)

    for line in file:
        line_strip = line.strip('\n')
        is_operation_row = '*' in line_strip or '+' in line_strip

        if is_operation_row:
            operations = line_strip.split()
        else:
            for index, elem in enumerate(line_strip):
                if len(number_strings) == index:
                    number_strings.append('')
                number_strings[index] += elem.strip()
    
    op_index = 0
    problem = []
    # add empty string at the end to wrap up parsing the math problems
    # if at any time an empty string is encountered in number_strings,
    # then it represents the space divider between each problem in the file
    number_strings.append('')
    for elem in number_strings:
        if elem == '': 
            problem.append(operations[op_index])
            math_problems.append(problem)
            problem = []
            op_index += 1
            continue
        problem.append(int(elem))

    file.close()
    return math_problems

def get_sum_math_problem_outputs(math_problems):
    '''
    Calculates the output for each math problem (only multiplication or addition) and returns the
    sum of all outputs.
    '''
    sum = 0
    for problem in math_problems:
        if problem[-1] == "*":
            product = 1
            for i in range(len(problem) - 1):
                product *= problem[i]
            sum += product
        if problem[-1] == "+":
            total = 0
            for i in range(len(problem) - 1):
                total += problem[i]
            sum += total
    return sum

def solve_part_one(math_problems):
    '''
    Returns the sum of the max output voltage per battery group where exactly 2 are turned on
    '''
    return get_sum_math_problem_outputs(math_problems)

def solve_part_two(math_problems):
    '''
    Returns the sum of the max output voltage per battery group where exactly 12 are turned on
    '''
    return get_sum_math_problem_outputs(math_problems)

def main():
    test_math_problems = parse_file(TEST_FILE_NAME)
    assert(solve_part_one(test_math_problems) == 4277556)
    test_math_problems = parse_file_part_two(TEST_FILE_NAME)
    assert(solve_part_two(test_math_problems) == 3263827)

    math_problems = parse_file(INPUT_FILE_NAME)
    print('Part One:', solve_part_one(math_problems))
    math_problems = parse_file_part_two(INPUT_FILE_NAME)
    print('Part Two:', solve_part_two(math_problems))

main()
