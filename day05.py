with open('input/05.txt') as f:
    buttons = [b[1:-1] for b in [line.rstrip() for line in f][0].split(' ')]


def press_button(button_pressed, current_value):
    if '>' in button_pressed:  # Replace all instances of the 1st digit with the 2nd
        first = button_pressed[0]
        second = button_pressed[-1]
        new_value = ''
        for i, digit in enumerate(current_value):
            if digit == first:
                new_value += second
            else:
                new_value += digit
        return new_value
    if button_pressed == 'oct':  # Make it be in base 8
        new_value = format(int(current_value), 'o')
        if len(new_value) > 4:  # For part 2, but it doesn't affect part 1
            return current_value
        return format(int(current_value), 'o')
    if '*' in button_pressed:  # Multiply current value by button
        button_value = button_pressed[-1]
        new_value = int(current_value) * int(button_value)
        if new_value > 9999:  # For part 2, but it doesn't affect part 1
            return current_value
        return str(new_value)
    if button_pressed == 'bksp':  # Delete last number
        if len(current_value) == 1:
            return '0'
        return current_value[:-1]
    if '/' in button_pressed:  # Divide, rounding down
        button_value = button_pressed[-1]
        return str(int(current_value) // int(button_value))
    # If we reach this part of the code, then we are simply concatenating a digit
    if current_value == '0':  # If the display is zero, just return the new digit (prevent leading zero)
        return button_pressed
    if len(current_value) == 4:  # For part 2, but it doesn't break part 1
        return current_value
    return current_value + button_pressed  # After handling special cases, simply concatenate


def update_display(d_value, b_pressed, checked_dict, p_values):
    # If the display shows X and you press button Y, it will always return the same result
    # So we can store those results in checked_dict. This function checks if we've seen this
    # state before and if so, returns the result from checked_dict. If not, then it calls the
    # function to calculate the new value
    d_value = str(d_value)
    b_pressed = str(b_pressed)
    if (b_pressed, d_value) in checked_dict:
        # We've seen this state before, return the stored value from the dictionary
        new_value = checked[(b_pressed, d_value)]
    else:
        # This is a new state, so calculate the value, update the dict and the set of values
        new_value = press_button(b_pressed, d_value)
        p_values.add(str(new_value))
        checked_dict[(b_pressed, d_value)] = new_value
    if len(new_value) > 4:  # Debugging part 2
        raise ValueError(f"{new_value} is greater than 4: previous value: {d_value}; button: {b_pressed}")
    return new_value


checked = dict()
possible_values = set()
new_values = set('0')
total_presses = 0  # We'll use this to know when to get part 1's result
part_1_answer_sum = 0

while True:  # For part 1 we just need to do this 3 times
    value_count = len(possible_values)  # For part 2, get the current number of unique values
    for this_value in new_values:  # Push buttons after each new display state
        for this_button in buttons:
            display_value = update_display(this_value, this_button, checked, possible_values)

    new_values = possible_values.difference(new_values)  # Find all the new display states
    total_presses += 1
    if total_presses == 3:  # For part 1
        for v in possible_values:
            part_1_answer_sum += int(v)
    if len(possible_values) == value_count:  # If we haven't found any new display states, stop
        break


answer_sum = 0
for v in possible_values:
    answer_sum += int(v)
print(f"Part 1: {part_1_answer_sum}")
print(f"Part 2: {answer_sum}")
