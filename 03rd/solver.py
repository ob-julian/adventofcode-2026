import os

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read().splitlines()

def solver1(input_text):
    count = 0
    for i, line in enumerate(input_text):
        for j, letter in enumerate(line):
            if letter == '.':
                continue
            for k in range(1, min(len(input_text)-i, len(line)-j)):
                if input_text[i+k][j] == '#' and  input_text[i][j+k] == '#' and  input_text[i+k][j+k] == '#':
                    count += 1
    return count

def solver2(input_text):
    count = 0
    for i, line in enumerate(input_text):
        for j, _ in enumerate(line):
            for k in range(1, min(len(input_text)-i, len(line)-j)):
                for l in range(1, k+1):
                    if input_text[i+l][j] == "#" and input_text[i+k][j+l] == "#" and input_text[i][j+k-l] == "#" and input_text[i+k-l][j+k] == "#":
                        count += 1
    return count

if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 3")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))
