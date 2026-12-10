import argparse
from math import ceil

def has_pattern_of_length(barcode, pattern_length):

    code_length = len(barcode)

    # print()
    checker={}
    global_checker = True
    
    for i in range(0, pattern_length):
        if global_checker == False:
            break
        segments = ceil(code_length/pattern_length)
        # print(f"i: {i}, segments: {segments}")
        for s in range(segments):
            pos = i+(s*pattern_length)

            if pos >= code_length:
                break

            if i not in checker:
            # there is no need to save all could be just the barcode[pos]
            # but for debugging can we see each comparation
                checker[i] = (True, barcode[pos])
            # If x then ?, keep the old one, do nothing
            elif barcode[pos] == '?':
                pass
            # if ? then x (x is not ?), keep the current
            elif checker[i][1] == '?':
                checker[i] = (True, barcode[pos])
            # x then x (x is not ?), whatever, do nothing
            elif checker[i][1] == barcode[pos]:
                pass
            # if x then z (both not ?), false and break, dont need to compare more
            elif checker[i][1] != barcode[pos]:
                checker[i] = (False, barcode[pos])
                global_checker = False
                break

    return global_checker

def number_of_instructions(barcodes_string):
    barcodes_list = barcodes_string.split()

    total = 0

    for barcode in barcodes_list:
        for k in range(1, len(barcode)+1):
            result = has_pattern_of_length(barcode, k)
            if result == True:
                total = total + k
                break

    return total


if __name__ == '__main__':
    parser = argparse.ArgumentParser(prog='day 4')
    parser.add_argument('-f', '--file', required=True)

    args = parser.parse_args()
    print(f"Reading file: {args.file}")

    with open(args.file) as f:
        barcodes = f.read()
    f.closed

    result = number_of_instructions(barcodes)
    print(f"The total number of instructions required is {result}")

    one_big_code = barcodes.replace('\n', '')
    result = number_of_instructions(one_big_code)
    print(f"The total number of instructions required is {result}")