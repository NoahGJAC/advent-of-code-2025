def part_1() -> int:
    f = open("./day4/input.txt", "r")
    lines = f.readlines()
    prev = None
    curr = None
    next = None

    answer = 0
    for line_index, line in enumerate(lines):
        prev = curr
        curr = line
        next = lines[line_index+1] if line_index+1 < len(lines) else None
        for i, char in enumerate(curr):
            roll_count = 0
            if char == "@":
                if prev:
                    if i-1 >= 0 and prev[i-1] == "@":
                        print("TOP LEFT")
                        roll_count+=1
                    if prev[i] == "@":
                        roll_count+=1
                        print("TOP MIDDLE")
                    if i+1 < len(prev) and prev[i+1] == "@":
                        roll_count += 1
                        print("TOP RIGHT")
                if i > 0 and curr[i-1] == "@":
                    print("Left of curr")
                    roll_count+= 1
                if i+1 < len(curr) and curr[i+1] == "@":
                    print("right of curr")
                    roll_count+= 1
                if next:
                    if i-1 >= 0 and next[i-1] == "@":
                        print("BOTTOM LEFT")
                        roll_count+=1
                    if next[i] == "@":
                        roll_count+=1
                        print("BOTTOM MIDDLE")
                    if i+1 < len(next) and next[i+1] == "@":
                        roll_count += 1
                        print("BOTTOM RIGHT")
                print(answer, roll_count)
                answer = answer +1 if roll_count < 4 else answer

    return answer

def part_2(lines: list[str]) -> tuple[int,list[str]]:
    prev = None
    curr = None
    next = None

    answer = 0

    new_lines: list[str] = []
    for line_index, line in enumerate(lines):
        prev = curr
        curr = line
        next = lines[line_index+1] if line_index+1 < len(lines) else None
        for i, char in enumerate(curr):
            roll_count = 0
            if char == "@":
                if prev:
                    if i-1 >= 0 and prev[i-1] == "@":
                        print("TOP LEFT")
                        roll_count+=1
                    if prev[i] == "@":
                        roll_count+=1
                        print("TOP MIDDLE")
                    if i+1 < len(prev) and prev[i+1] == "@":
                        roll_count += 1
                        print("TOP RIGHT")
                if i > 0 and curr[i-1] == "@":
                    print("Left of curr")
                    roll_count+= 1
                if i+1 < len(curr) and curr[i+1] == "@":
                    print("right of curr")
                    roll_count+= 1
                if next:
                    if i-1 >= 0 and next[i-1] == "@":
                        print("BOTTOM LEFT")
                        roll_count+=1
                    if next[i] == "@":
                        roll_count+=1
                        print("BOTTOM MIDDLE")
                    if i+1 < len(next) and next[i+1] == "@":
                        roll_count += 1
                        print("BOTTOM RIGHT")
                print(answer, roll_count)
                if roll_count < 4:
                    curr = curr[:i] + "x" + curr[i+1:]
                    answer+=1

        new_lines.append(curr)

    return answer, new_lines

if __name__ == "__main__":
    print("PART 1:",part_1())

    f = open("./day4/input.txt", "r")
    total_answer, new_lines = part_2(f.readlines())
    while True:
        answer, new_lines = part_2(new_lines)
        if answer == 0:
            break
        total_answer+=answer
    
    print("PART 2:",total_answer)