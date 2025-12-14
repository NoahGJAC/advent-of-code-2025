def part_1() -> int:
    f = open("./day3/input.txt", "r")
    lines = f.readlines()

    answer = 0

    for line in lines:
        ones = 0
        tens = 0
        line = line.strip()
        # iterating over the line and setting two variables, tens is the priority variable, ones is lower priority.
        for i,char in enumerate(line):
            # If digit is less than or equal to ones variable, it will be less than tens due to the priority.
            if (digit:=int(char)) <= ones:
                continue

            # If digit is greater than tens (priority variable) and there is another digit left in the iteration set it to tens and reset ones.
            # There must be another digit left in iteration if we set the tens since 0000009 cannot be interpreted as tens = 9 and ones = 0.
            # Resetting ones will force the next iteration to assign the digit to ones (unless it is also 0).
            if digit > tens and i+1 < len(line):
                tens = digit
                ones = 0
            else:
                ones = digit

        answer += int(str(tens)+str(ones))

    return answer

if __name__ == "__main__":
    print(part_1())