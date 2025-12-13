import re

EXPRESSION = r"^([L|R])(\d+)"

def part_1() -> int:
    dial = 50
    zero_count = 0

    f = open("./day1/input.txt", "r")
    lines = f.readlines()

    for line in lines:
        if match := re.match(EXPRESSION, line):
            rotation, value = match.groups()
            value = int(value)

            dial = dial - value if rotation == "L" else dial + value
            dial = dial % 100

            # Only increment counter if dial finishes rotation on 0.
            if dial == 0:
                zero_count = zero_count + 1

    f.close()
    return zero_count

def part_2() -> int:
    dial = 50
    zero_count = 0

    f = open("./day1/input.txt", "r")
    lines = f.readlines()

    for line in lines:
        if match := re.match(EXPRESSION, line):
            rotation, value = match.groups()
            value = int(value)
            dial = dial - value if rotation == "L" else dial + value

            # Increment counter each time 0 is landed on during rotation. Example dial of -101 would result in +2.       
            zero_count += abs(dial//100)

            dial = dial % 100
    
    f.close()
    return zero_count

if __name__ == "__main__":
    print("Part 1:",part_1())
    print("Part 2:", part_2())