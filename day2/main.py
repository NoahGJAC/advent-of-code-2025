import re

EXPRESSION = r'(\d+)-(\d+)'

def part_1():
    answer: int = 0
    f = open("./day2/input.txt", "r")
    input = f.read()

    id_ranges = re.findall(EXPRESSION, input)
    id_ranges = [tuple(map(int, id)) for id in id_ranges]
    
    for id_range in id_ranges:
        for id in range(id_range[0], id_range[1]+1):
            str_id = str(id)
            if len(str_id) % 2 == 0 and str_id[0:(len(str_id)//2)] == str_id[len(str_id)//2:]:
                answer+=id
    
    return answer

if __name__ == "__main__":
    print(part_1())