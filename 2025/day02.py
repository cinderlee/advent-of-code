# Day 2: Gift Shop

import re

INPUT_FILE_NAME = "./inputs/day02input.txt"
TEST_FILE_NAME = "./inputs/day02testinput.txt"

def parse_file(file_nm):
    '''
    Returns a list of valid product id ranges [start, end]
    '''
    file = open(file_nm, 'r')

    ranges = file.readline().strip('\n').split(',')
    product_id_ranges = []
    for product_id_range_string in ranges:
        product_id_range = product_id_range_string.split('-')
        product_id_ranges.append([int(product_id_range[0]), int(product_id_range[1])])

    file.close()
    return product_id_ranges

def get_sum_invalid_product_ids(product_id_ranges, regex_match):
    '''
    Returns sum of invalid product ids within all ranges that match a pattern.
    '''
    sum = 0
    for [start, end] in product_id_ranges:
        for num in range(start, end + 1):
            num_string = str(num)
            match = re.fullmatch(regex_match, num_string)
            if match:
                sum += num
    return sum

def solve_part_one(product_id_ranges):
    '''
    Returns sum of invalid product ids within all ranges. An invalid product id is made up of 
    a sequence of digits repeated twice.
    '''
    return get_sum_invalid_product_ids(product_id_ranges, r"(\d+)\1")

def solve_part_two(product_id_ranges):
    '''
    Returns sum of invalid product ids within all ranges. An invalid product id is made up of 
    a sequence of digits that repeats multiple times (ex: 123123123 -- repeats 3 times).
    '''
    return get_sum_invalid_product_ids(product_id_ranges, r"(\d+)\1+")

def main():
    test_product_id_ranges = parse_file(TEST_FILE_NAME)
    assert(solve_part_one(test_product_id_ranges) == 1227775554)
    assert(solve_part_two(test_product_id_ranges) == 4174379265)

    product_id_ranges = parse_file(INPUT_FILE_NAME)
    print('Part One:', solve_part_one(product_id_ranges))
    print('Part Two:', solve_part_two(product_id_ranges))

main()