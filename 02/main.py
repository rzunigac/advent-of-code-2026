import argparse

WAYPOINT_PATTERN = list('roygbv')
WLEN = len(WAYPOINT_PATTERN)

def travel_distance(next_waypoint, initial_waypoint='r'):
    initial_index = WAYPOINT_PATTERN.index(initial_waypoint) +1
    next_index = WAYPOINT_PATTERN.index(next_waypoint) + 1

    if next_index > initial_index:
        distance = (next_index - initial_index)
    else:
        distance = WLEN - initial_index + next_index

    return distance

def move_to(next_waypoint, initial_waypoint='r', current_travel=0):

    distance = travel_distance(next_waypoint, initial_waypoint) + current_travel
    return next_waypoint, distance

def run_program(program):
    current = 'r'
    travel = 0
    for e in program:
        current, travel = move_to(e, current, travel)

    return current, travel

def rearrange_program(program, initial_waypoint='r'):

    counter = {}
    for c in program:
        if c in counter:
            counter[c] = counter[c] + 1
        else:
            counter[c] = 1

    initial_index = WAYPOINT_PATTERN.index(initial_waypoint)

    new_program = ''

    for i in range(WLEN):
        current_w = WAYPOINT_PATTERN[initial_index - i]
        if current_w in counter:
            new_program = new_program + current_w*counter[current_w]    

    return new_program

if __name__ == '__main__':
    parser = argparse.ArgumentParser(prog='day 2')
    parser.add_argument('-f', '--file', required=True)

    args = parser.parse_args()
    print(f"Reading file: {args.file}")

    with open(args.file) as f:
        program = f.readline().strip()
    f.closed

    print(f"Program has {len(program)} instructions")

    print("Running program ...")
    current, travel = run_program(program)
    print(f"We travel {travel}")

    print("Rearranging program ...")
    new_program = rearrange_program(program)
    current, travel = run_program(new_program)
    print(f"We travel {travel} with the new program")