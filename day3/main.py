def recursive_find_highest_digits(digit_count: int, line: str) -> str:
    """
    Docstring for recursive_find_highest_digits
    
    :param digit_count: The current position of the digit in the overall number. Example: digit count of 2 means it is in the tens position. 1 is the ones position.
    :type digit_count: int
    :param line: The input line to find the highest digit in.
    :type line: str
    :return base case: Returns an empty string if the base case of digit_count being less than/equal to 0 or if the length of the input line is less than the digit_count. 
    The second scenario means that the overall number cannot be completed.
    :return recursive str: Returns the highest number found for that digit position and appends the recursive call with the next digit count (if in hundreds position, repeat with tens position, and so on) and the spliced input line.
    """
    # Loop through the line until the length minus number position (e.g. tens needs to loop until 2nd to last number, tens cannot be the last number in the string)
    # return the str(number)+recursive_call(). Remove all the numbers that come before and including the number found.
    # Example: 123456789 with digit_count 3 will find highest number = 7 and call itself with count 2 and [89]. The recursion will resolve with 789.
    if digit_count > len(line) or digit_count <= 0:
        return ""
    
    highest_number = 0
    index_of_current_highest_number = 0
    for i, char in enumerate(line):
        if i + digit_count > len(line):
            break
        if  (digit:=int(char)) > highest_number:
            highest_number = digit
            index_of_current_highest_number = i

    return str(highest_number) + recursive_find_highest_digits(digit_count = digit_count-1, line = line[index_of_current_highest_number+1:])

def part_1() -> int:
    f = open("./day3/input.txt", "r")
    lines = f.readlines()

    answer = 0
    for line in lines:
        answer += int(recursive_find_highest_digits(digit_count=2,line=line.strip()))

    return answer


def part_2() -> int:
    f = open("./day3/input.txt", "r")
    lines = f.readlines()

    answer = 0
    for line in lines:
        answer += int(recursive_find_highest_digits(digit_count=12,line=line.strip()))


    return answer

def part_1_old() -> int:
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

        print(line, tens, ones)
        answer += int(str(tens)+str(ones))

    return answer

if __name__ == "__main__":
    print(part_1())
    print(part_2())