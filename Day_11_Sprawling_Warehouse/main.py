with open("input.txt") as f:
    instructions = []
    for line in f:
        parts = line.split()
        if len(parts) == 5:
            val_plus = int(parts[4]) if parts[3] == '+' else 0
            val_minus = int(parts[2]) if parts[3] == '-' else 0
            instructions.append((parts[3], val_minus, val_plus))
        elif len(parts) == 9:
            val_plus = int(parts[4]) if parts[3] == '+' else 0
            val_minus = int(parts[2]) if parts[3] == '-' else 0
            threshold = int(parts[8])
            instructions.append((parts[3], val_minus, val_plus, parts[7], threshold))

def reverse_operation(lo, hi, op, val_minus, val_plus):
    if op == '+':
        return lo - val_plus, hi - val_plus
    else:
        return val_minus - hi, val_minus - lo

def intersect(lo, hi, c_lo, c_hi):
    n_lo = max(lo, c_lo)
    n_hi = min(hi, c_hi)
    return (n_lo, n_hi) if n_lo <= n_hi else None

def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = merged[-1]
        if lo <= prev_hi + 1:
            merged[-1] = (prev_lo, max(prev_hi, hi))
        else:
            merged.append((lo, hi))
    return merged

INF = 10**30
intervals = [(2026, 2026)]

for instr in reversed(instructions):
    next_intervals = []
    op, val_minus, val_plus = instr[0], instr[1], instr[2]

    for lo, hi in intervals:
        if len(instr) == 3:
            next_intervals.append(reverse_operation(lo, hi, op, val_minus, val_plus))

        elif len(instr) == 5:
            sign, threshold = instr[3], instr[4]

            p_lo, p_hi = reverse_operation(lo, hi, op, val_minus, val_plus)
            if sign == '<':
                valid = intersect(p_lo, p_hi, -INF, threshold - 1)
            else:
                valid = intersect(p_lo, p_hi, threshold + 1, INF)
            if valid:
                next_intervals.append(valid)

            if sign == '<':
                invalid = intersect(lo, hi, threshold, INF)
            else:
                invalid = intersect(lo, hi, -INF, threshold)
            if invalid:
                next_intervals.append(invalid)

    intervals = merge_intervals(next_intervals)

total_solutions = sum(hi - lo + 1 for lo, hi in intervals)
min_x = intervals[0][0] if intervals else None
max_x = intervals[-1][1] if intervals else None

print(total_solutions)
