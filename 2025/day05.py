# Day 5: Cafeteria

INPUT_FILE_NAME = "./inputs/day05input.txt"
TEST_FILE_NAME = "./inputs/day05testinput.txt"

def parse_file(file_nm):
    '''
    Returns a list of valid fresh ingredient id range, and a list of available ids to check for.
    '''
    ingredient_id_ranges = []
    available_ids = []
    file = open(file_nm, 'r')
    is_range = True
    for line in file:
        string = line.strip('\n')
        if string == '':
            is_range = False
            continue

        if is_range:
            start, end = string.split('-')
            ingredient_id_ranges.append([int(start), int(end)])
        else:
            available_ids.append(int(string))

    file.close()
    return ingredient_id_ranges, available_ids

def get_num_fresh_ingredient_ids(ingredient_id_ranges, available_ids):
    '''
    Returns the number of available ids that are fresh -- meaning its id falls within any of the valid
    ingredient id ranges.
    '''
    count = 0
    for id in available_ids:
        found = False
        for start, end in ingredient_id_ranges:
            if id >= start and id <= end:
                count += 1
                found = True
                break
        if found:
            continue

    return count

def get_num_fresh_ids(ingredient_id_ranges):
    '''
    Returns the number of possible ingredient ids that would be fresh. Ranges can overlap. 
    '''
    lst = []
    # Sort first to compare overlaps against the most recent range
    sorted_ranges = sorted(ingredient_id_ranges)
    for start, end in sorted_ranges:
        if len(lst) == 0:
            lst.append([start, end])
            continue
        last_range = lst[-1]
        id_range_start, id_range_end = last_range
        if (start >= id_range_start and start <= id_range_end) or (id_range_start >= start and id_range_start <= end):
            lst[-1] = [min(id_range_start, start), max(id_range_end, end)]
        else:
            lst.append([start, end])
    count = 0
    for id_range in lst:
        count += id_range[1] - id_range[0] + 1
    return count

def solve_part_one(ingredient_id_ranges, available_ids):
    return get_num_fresh_ingredient_ids(ingredient_id_ranges, available_ids)

def solve_part_two(ingredient_id_ranges):
    return get_num_fresh_ids(ingredient_id_ranges)

def main():
    test_ingredient_id_ranges, test_available_ids = parse_file(TEST_FILE_NAME)
    assert(solve_part_one(test_ingredient_id_ranges, test_available_ids) == 3)
    assert(solve_part_two(test_ingredient_id_ranges) == 14)

    ingredient_id_ranges, available_ids = parse_file(INPUT_FILE_NAME)
    print('Part One:', solve_part_one(ingredient_id_ranges, available_ids))
    print('Part Two:', solve_part_two(ingredient_id_ranges))

main()
