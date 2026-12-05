import argparse

TREE='#'
GROUND='.'

def string_to_grid(mapstring):
    rows = mapstring.split()
    lrows = len(rows)
    lcols = len(rows[0])

    grid = {
            'data' : {},
            'rows': lrows,
            'cols': lcols
        }
    
    for i in range(lrows):
        cols = list(rows[i])
        for j in range(lcols):
            grid['data'][(i,j)] = cols[j]

    # print(grid)
    return grid

def has_square(grid, position=(0,0), size=5):

    x = position[0]
    y = position[1]
    delta = size - 1 # zero indexed

    # No squares of size smaller than 1, a '#' alone is not a square of size 1
    if size <= 1:
        return False

    # if is displaced or bigger return false
    # also capture if coordinates are out of the grid
    if  x + size > grid['rows'] or \
        y + size > grid['cols']:
        return False

    # if you are in ground, there is no square
    if grid['data'][position] == GROUND:
        return False

    if grid['data'][(x, y)] == TREE and\
        grid['data'][(x+delta, y)] == TREE and\
        grid['data'][(x, y+delta)] == TREE and\
        grid['data'][(x+delta, y+delta)] == TREE:
        return True
    else:
        return False
        

def count_squares(grid):
    # forloop validate position and different sizes

    responses = []

    for size in range(1, grid['rows'] + 1):
        for i in range(grid['rows']):
            for j in range(grid['cols']):
                response = has_square(grid, position=(i,j), size=size)
                if response == True:
                    responses.append(response)

    return len(responses)
    


if __name__ == '__main__':
    parser = argparse.ArgumentParser(prog='day 3')
    parser.add_argument('-f', '--file', required=True)

    args = parser.parse_args()
    print(f"Reading file: {args.file}")

    with open(args.file) as f:
        mapstring = f.read()
    f.closed

    grid = string_to_grid(mapstring)
    squares = count_squares(grid)

    print(f"There are {squares} squares in the map")
    