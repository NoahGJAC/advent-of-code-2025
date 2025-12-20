def part_1():
    f = open("./day6/input.txt", "r")
    lines = [line.strip().split() for line in f.readlines()]
    operations = list(zip(*lines))
    answer = 0
    for operation in operations:
        operator = operation[-1]
        numbers = [int(number) for number in operation[:-1]]
        if operator == "*":
            value = 1
            for number in numbers:
                value *= number

        if operator == "+":
            value = 0
            for number in numbers:
                value += number

        answer += value
    return answer

if __name__ == "__main__":
    print(part_1())