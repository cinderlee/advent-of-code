# Day 3: Lobby

INPUT_FILE_NAME = "./inputs/day03input.txt"
TEST_FILE_NAME = "./inputs/day03testinput.txt"

def parse_file(file_nm):
    '''
    Returns a list of battery groups
    '''
    battery_groups = []

    file = open(file_nm)
    for line in file:
        arr = line.strip('\n')
        numbers = []
        for num in arr:
            numbers.append(int(num))
        battery_groups.append(numbers)
    file.close()

    return battery_groups

def get_number_from_place_values(places):
    '''
    Returns the number represented by its place values. For example [1, 2, 3] is 123.
    '''
    number = 0
    largest_tenth_power = len(places) - 1
    for i in range(len(places)):
        number += places[i] * (10 ** (largest_tenth_power - i))
    return number

def get_sum_output_voltage(battery_groups, num_digits):
    '''
    Returns the sum of the max output voltage per battery group.
    The max output voltage is the n largest batteries in sequence (choosing 8 and 9 results in 89 jolts)
    '''
    sum = 0
    for group in battery_groups:
        places = []
        start_index = 0
        last_index = len(group) - num_digits + 1
        while (len(places) != num_digits):
            max_num = max(group[start_index : last_index])
            places.append(max_num)

            # look for next number after the current one
            while (group[start_index] != max_num):
                start_index += 1
            start_index += 1
            # calculate the last possible index for the next digit 
            last_index = len(group) - (num_digits - len(places)) + 1
        
        sum += get_number_from_place_values(places)
    return sum

def solve_part_one(battery_groups):
    '''
    Returns the sum of the max output voltage per battery group where exactly 2 are turned on
    '''
    return get_sum_output_voltage(battery_groups, 2)

def solve_part_two(battery_groups):
    '''
    Returns the sum of the max output voltage per battery group where exactly 12 are turned on
    '''
    return get_sum_output_voltage(battery_groups, 12)

def main():
    test_battery_groups = parse_file(TEST_FILE_NAME)
    assert(solve_part_one(test_battery_groups) == 357)
    assert(solve_part_two(test_battery_groups) == 3121910778619)

    battery_groups = parse_file(INPUT_FILE_NAME)
    print('Part One:', solve_part_one(battery_groups))
    print('Part Two:', solve_part_two(battery_groups))

main()
