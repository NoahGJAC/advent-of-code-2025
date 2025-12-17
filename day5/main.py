import re
from functools import reduce

def part_1() -> int:
    f = open("./day5/input.txt", "r")
    input = f.read()
    answer = 0

    valid_id_ranges: list[range] = []
    RANGE_EXPRESSION = r'^(\d+)-(\d+)\n'
    range_pattern = re.compile(RANGE_EXPRESSION, re.MULTILINE)

    ids = list[int]
    ID_EXPRESSION = r'^(\d+)\n'
    id_pattern = re.compile(ID_EXPRESSION, re.MULTILINE)

    valid_id_ranges = [range(int(r[0]), int(r[1]) +1) for r in re.findall(range_pattern,input)]

    ids = [int(id) for id in re.findall(id_pattern,input)]
    for id in ids:
        if any(id in range for range in valid_id_ranges):
            answer+=1
    return answer

def part_2() -> int:
    f = open("./day5/input.txt", "r")
    input = f.read()
    answer = 0

    valid_id_ranges: list[tuple[int, int]] = []
    RANGE_EXPRESSION = r'^(\d+)-(\d+)\n'
    range_pattern = re.compile(RANGE_EXPRESSION, re.MULTILINE)

    valid_id_ranges = [(int(r[0]), int(r[1])+1) for r in re.findall(range_pattern,input)]
    valid_id_ranges.sort(key = lambda x:x[0])

    current_number: int = 0
    for start, end in valid_id_ranges:
        if current_number < start:
            answer += end - start
        elif end - current_number > 0:
            answer += end - current_number
        current_number = max(current_number, end)

    return answer

if __name__ == "__main__":
    #print("PART 1:",part_1())
    print("PART 2:",part_2())