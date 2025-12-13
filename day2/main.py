import re

RANGES_EXPRESSION = r'(\d+)-(\d+)'

def part_1():
    # Expression is any number repeated exactly once. (1212) will match.
    EXPRESSION = r'^(\d+)\1$'
    answer: int = 0
    f = open("./day2/input.txt", "r")
    input = f.read()

    id_ranges = re.findall(RANGES_EXPRESSION, input)
    id_ranges = [tuple(map(int, id)) for id in id_ranges]
    
    for id_range in id_ranges:
        for id in range(id_range[0], id_range[1]+1):
            str_id = str(id)
            if len(str_id) % 2 == 0 and re.match(EXPRESSION, str_id):
                answer+=id
    
    return answer

def part_2():
    # Expression is any number repeated multiple times (121212) will match.
    EXPRESSION = r'^(\d+)\1+$'
    answer: int = 0
    f = open("./day2/input.txt", "r")
    input = f.read()

    id_ranges = re.findall(RANGES_EXPRESSION, input)
    id_ranges = [tuple(map(int, id)) for id in id_ranges]
    
    for id_range in id_ranges:
        for id in range(id_range[0], id_range[1]+1):
            str_id = str(id)
            if re.match(EXPRESSION, str_id):
                answer+=id
    
    return answer
if __name__ == "__main__":
    print(part_1())
    print(part_2())