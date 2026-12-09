with open('input/08.txt') as f:
    puzzle_input = [line.rstrip() for line in f]

password_seed = puzzle_input[0].split(' ')[-1]
password_start = int(puzzle_input[1].split(' ')[-1])
password_length = int(puzzle_input[2].split(' ')[-1])

goal_seed_length = password_start + password_length
i = 0

while len(password_seed) < goal_seed_length:
    password_seed += ''.join(reversed(password_seed[i: 2*i + 1]))
    #print(password_seed)
    i += 1

print(password_seed[password_start - 1: password_start + password_length -1])
