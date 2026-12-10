import argparse
import re

def detect_button(button):
    # append, multiply, divide, replace, octal, backspace
    operation = None
    value = None

    if button.isdigit():
        operation = 'append'
        value = int(button)

    elif re.match(r"\*", button):
        operation = 'multiplication'
        value = int(button[1:])

    elif re.match(r"/", button):
        operation = 'division'
        value = int(button[1:])

    elif re.match(r"\d->\d", button):
        operation = 'replacement'
        val = button.split('->')
        value = [int(val[0]), int(val[1]) ]

    elif button == 'oct':
        operation = 'octal'
    elif button == 'bksp':
        operation= 'remove'

    return operation, value

def microwave(display: str, button):
    operation, value = detect_button(button)
    new_display = display

    if operation == 'append':
        if display == '0':
            new_display = str(value)
        else:
            new_display = display + str(value)

    elif operation == 'multiplication':
        new_display = int(display) * value

    elif operation == 'division':
        new_display = int( int(display) / value )

    elif operation == 'replacement':
        new_display = display.replace(str(value[0]), str(value[1]))

    elif operation == 'octal':
        new_display = str(oct(int(display)))[2:]

    elif operation == 'remove':
        new_display= display[:-1] if len(display) > 1 else 0

    return str(new_display)


def string_to_button_list(buttons_string):
    buttons = buttons_string\
                    .strip('\n')\
                    .replace('[', '')\
                    .replace(']', '')\
                    .split(' ')
    return buttons

def create_sequences(buttons_list):

    seq = [[b] for b in buttons_list]

    for i in range(2):
        new_seq = []

        for s in seq:
            for b in buttons_list:
                if len(s) > i:
                    new_seq.append(s+[b])

        seq.extend(new_seq)

    # print(seq)
    return seq

def follow_sequence(initial_display: str, sequence):

    display = initial_display
    for button in sequence:
        display = microwave(display=display, button=button)

    return display

def run_all_sequences_from_buttons(button_list):
    sequence = create_sequences(button_list)

    results = {}

    for seq in sequence:
        result = int(follow_sequence('0', seq))
        if result not in results:
            results[result] = 'something'

    return results.keys()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(prog='day 4')
    parser.add_argument('-f', '--file', required=True)

    args = parser.parse_args()
    print(f"Reading file: {args.file}")

    with open(args.file) as f:
        buttons_string = f.read()
    f.closed

    button_list = string_to_button_list(buttons_string)
    print(button_list)
    results = run_all_sequences_from_buttons(button_list)

    print(f"There is {len(results)} results")

    print(f"The sum of all the results is {sum(results)}")