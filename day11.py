
import re


def parse_program(filename):
    program = []

    with open(filename) as f:
        for line in f:
            line = line.strip()

            if not line or not line.startswith("acc ="):
                continue

            match = re.fullmatch(
                r"acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)"
                r"(?: if acc ([<>]) (-?\d+))?",
                line
            )

            if not match:
                raise ValueError(f"Cannot parse instruction: {line}")

            add, subtract, cmp, threshold = match.groups()

            if add is not None:
                op, value = "+", int(add)
            else:
                op, value = "-", int(subtract)

            cond = None
            if cmp is not None:
                cond = (cmp, int(threshold))

            program.append((op, value, cond))

    return program


def condition_holds(x, cond):
    if cond is None:
        return True

    op, y = cond
    return x < y if op == "<" else x > y


# -------------------------
# Part 1
# -------------------------

def part1(program, start=2026):
    acc = start

    for op, value, cond in program:
        if not condition_holds(acc, cond):
            continue

        if op == "+":
            acc += value
        else:
            acc = value - acc

    return acc


# -------------------------
# Part 2
# -------------------------

def normalize(intervals):
    if not intervals:
        return []

    intervals.sort()
    result = [intervals[0]]

    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = result[-1]

        if lo <= prev_hi + 1:
            result[-1] = (prev_lo, max(prev_hi, hi))
        else:
            result.append((lo, hi))

    return result


def clip(lo, hi, lower=None, upper=None):
    if lower is not None:
        lo = max(lo, lower)

    if upper is not None:
        hi = min(hi, upper)

    if lo <= hi:
        return (lo, hi)

    return None


def reverse_instruction(intervals, op, value, cond):
    result = []

    if cond is None:
        active_lower, active_upper = None, None
        inactive_lower, inactive_upper = 1, 0  # Empty range

    elif cond[0] == "<":
        y = cond[1]
        active_lower, active_upper = None, y - 1
        inactive_lower, inactive_upper = y, None

    else:
        y = cond[1]
        active_lower, active_upper = y + 1, None
        inactive_lower, inactive_upper = None, y

    for a, b in intervals:

        # Branch 1: instruction is skipped.
        skipped = clip(
            a, b, inactive_lower, inactive_upper
        )

        if skipped is not None:
            result.append(skipped)

        # Branch 2: instruction executes.
        if op == "+":
            lo = a - value
            hi = b - value
        else:
            lo = value - b
            hi = value - a

        executed = clip(
            lo, hi, active_lower, active_upper
        )

        if executed is not None:
            result.append(executed)

    return normalize(result)


def part2(program, target=2026):
    possible = [(target, target)]

    for op, value, cond in reversed(program):
        possible = reverse_instruction(
            possible, op, value, cond
        )

    count = sum(hi - lo + 1 for lo, hi in possible)

    return count, possible


# -------------------------
# Run
# -------------------------

program = parse_program("input.txt")

print("Instructions:", len(program))
print("Part 1:", part1(program))

count, intervals = part2(program)

print("Part 2:", count)


# at this point i full on gave up/thanks jonathan paulson