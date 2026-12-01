with open('input/01.txt') as f:
    lines = [int(line.rstrip()) for line in f]

entries = dict()
for line in lines:
    if line not in entries:
        entries[line] = 0
    else:
        entries[line] += 1

sorted_entry_keys = sorted(entries, key=entries.get, reverse=True)
print(f"Part 1: {sorted_entry_keys[0] * sorted_entry_keys[1] * sorted_entry_keys[2]}")
print(f"Part 2: {sorted_entry_keys[-1] * sorted_entry_keys[-2] * sorted_entry_keys[-3]}")
