import argparse
import math

TOP_ELEMENTS = 3
BOTTOM_ELEMENTS = 3

parser = argparse.ArgumentParser(prog='day 1')
parser.add_argument('-f', '--file', required=True)

args = parser.parse_args()
print(f"Reading file: {args.file}")

counter = {}
inverse_counter = {1: []}

with open(args.file) as f:
    for line in f:
        element = int(line.strip())
        if not element in counter:
            counter[element] = 1
            inverse_counter[1].append(element)
        else:
            counter[element] = counter[element] + 1
            if not counter[element] in inverse_counter:
                inverse_counter[counter[element]] = [element]
            else:
                inverse_counter[counter[element]].append(element)
            inverse_counter[counter[element] - 1].remove(element)
f.closed

#########
top_items_candidate = []

for i in range(max(inverse_counter.keys()), 0, -1):
    if len(top_items_candidate) < TOP_ELEMENTS:
        top_items_candidate.extend(inverse_counter[i])
    else:
        break

top_items = top_items_candidate[:3]
print(f"Top {TOP_ELEMENTS} elements multiplication: ")
print(math.prod(top_items))

#########
bottom_items_candidate = []

for i in range(1, max(inverse_counter.keys())):
    if len(bottom_items_candidate) < BOTTOM_ELEMENTS:
        bottom_items_candidate.extend(inverse_counter[i])
    else:
        break

bottom_items = bottom_items_candidate[:3]
print(f"Bottom {TOP_ELEMENTS} elements multiplication: ")
print(math.prod(bottom_items))