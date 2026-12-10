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
    
    for y in range(lrows):
        cols = list(rows[y])
        for x in range(lcols):
            grid['data'][(x,y)] = cols[x]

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

    # NW, NE, SW, SE 
    if grid['data'][(x, y)] == TREE and\
        grid['data'][(x+delta, y)] == TREE and\
        grid['data'][(x, y+delta)] == TREE and\
        grid['data'][(x+delta, y+delta)] == TREE:
        return True
    else:
        return False        

def has_rotated_square(grid, position=(0,0), size=5, rotation=0):

    #should we so all the validations ? maybe not

    x = position[0]
    y = position[1]
    delta = size - 1 # zero indexed

    # we are repeating the same squares
    if rotation >= delta:
        return False

    # No squares of size smaller than 1, a '#' alone is not a square of size 1
    if size <= 1:
        return False

    # if is displaced or bigger return false
    # also capture if coordinates are out of the grid
    if  x + size > grid['rows'] or \
        y + size > grid['cols']:
        return False

    #NW, NE, SW, SE 
    if grid['data'][(x+rotation, y)] == TREE and\
        grid['data'][(x+delta, y+rotation)] == TREE and\
        grid['data'][(x, y+delta-rotation)] == TREE and\
        grid['data'][(x+delta-rotation, y+delta)] == TREE:
        return True
    else:
        return False

def count_squares(grid, count_rotated = False):
    # forloop validate position and different sizes

    responses = []

    for size in range(1, grid['rows'] + 1):
        for y in range(grid['rows']):
            for x in range(grid['cols']):
                # print(x,y)
                if count_rotated == False:
                    response = has_square(grid, position=(x,y), size=size)
                    if response == True:
                        responses.append(response)

                # check rotated squares
                # disgustingly underperformant, 
                # instead of start checking rotations from every point 
                # we should check IF a given tree is a rotated square
                else:
                    print(f"Checking size: {size}")
                    for rotation in range(0, x+size):
                        response = has_rotated_square(grid, position=(x,y), size=size, rotation=rotation)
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

    squares = count_squares(grid, count_rotated=True)
    print(f"There are {squares} squares in the map, counting rotated ones")
    