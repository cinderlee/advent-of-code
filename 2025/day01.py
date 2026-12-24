# Day 1: Secret Entrance

INPUT_FILE_NAME = "./inputs/day01input.txt"
TEST_FILE_NAME = "./inputs/day01testinput.txt"
DIAL_START = 50

def parse_file(file_nm):
    '''
    Returns a list of dial rotations [L | R, number].
    If the operation is L, the amount is negative. Otherwise, amount is positive.
    '''
    rotations = []

    file = open(file_nm)
    for line in file:
        direction = line[0]
        amount = int(line.strip('\n')[1:])
        rotations.append([direction , amount])
    file.close()

    return rotations

def count_num_times_rotation_end_at_zero(rotations):
    '''
    Counts the number of times the dial points at 0 after a rotation.
    The dial is a circle, meaning that turning left from 0 results in 99 / turning right from 99 is 0.
    '''
    counter = 0
    dial = DIAL_START
    for [direction, amount] in rotations:
        rotation = amount if direction == 'R' else amount * -1
        dial = (dial + rotation) % 100
        if dial == 0:
            counter += 1
    return counter

def count_num_times_rotation_encounters_zero(rotations):
    '''
    Counts the number of times the dial encounters 0 during a rotation (not necessarily end at).
    The dial is a circle, meaning that turning left from 0 results in 99 / turning right from 99 is 0.
    '''
    counter = 0
    dial = DIAL_START
    for [direction, amount] in rotations:
        cycles = amount // 100 
        counter += cycles

        displacement = amount % 100
        next_dial = dial + displacement if direction == 'R' else dial + (displacement * -1)
        # don't double count if starting point was 0 and going left to be -5
        if dial != 0 and (next_dial >= 100 or next_dial <= 0):
            counter += 1
        dial = next_dial % 100
    return counter

def solve_part_one(rotations):
    return count_num_times_rotation_end_at_zero(rotations)

def solve_part_two(rotations):
    return count_num_times_rotation_encounters_zero(rotations)

def main():
    test_rotations = parse_file(TEST_FILE_NAME)
    assert(solve_part_one(test_rotations) == 3)
    assert(solve_part_two(test_rotations) == 6)

    rotations = parse_file(INPUT_FILE_NAME)
    print('Part One:', solve_part_one(rotations))
    print('Part Two:', solve_part_two(rotations))

main()
