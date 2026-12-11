import os

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read().splitlines()
        

VALUES = "roygbv"

def solver1(input_text):
    count = 0
    for line in input_text:
        count += rec_1(line, "")
    return count

def rec_1(line, pattern):
    if len(line) <= len(pattern):
        return len(pattern)
    
    if len(pattern) != 0:
        repeats = len(line) // len(pattern) +1
        matcher = (pattern * repeats)[:len(line)]

        match = True
        for i, j in enumerate(line):
            if not (j == "?" or j == matcher[i]):
                match = False
                break

        if match:
            return len(pattern)
            
    
    if line[len(pattern)] == "?":
        return min([rec_1(line, pattern+j) for j in VALUES])
    return rec_1(line, pattern+line[len(pattern)])

def solver2(input_text):
    return find_len("".join(input_text))

def find_len(code):
    if len(code.replace("?","")) == 0:
        return 1
    init = 1
    while len(code[:init].replace("?","")) == 0:
        init += 1

    for i in range(init, len(code)):
        pattern = code[:i]

        repeats = len(code) // len(pattern) +1
        matcher = (pattern * repeats)[:len(code)]

        match = True
        for j in range(len(code)):
            co = code[j]
            pa = matcher[j]
            if not (co == pa or co == "?" or pa == "?"):
                match = False
                break

        if match:
            return i

if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 4")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))
