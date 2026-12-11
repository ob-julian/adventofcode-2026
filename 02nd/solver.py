import os

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read()


def solver1(input_text):
    count = 1
    for i in input_text:
        while get_pos(count) != i:
            count += 1
        count += 1
    count -=1
    return count

def solver2(input_text):
    order = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    ordered = "".join(sorted(input_text, key=order.__getitem__))
    return solver1(ordered)

def solver2_1(input_text):
    amount = [0,0,0,0,0,0]
    for i in input_text:
        point = 0
        match i:
            case "v":
                point = 5
            case "b":
                point = 4
            case "g":
                point = 3
            case "y":
                point = 2
            case "o":
                point = 1
        amount[point] += 1
    
    return solver1("r"*amount[0] + "v"*amount[5] + "b"*amount[4] + "g"*amount[3] + "y"*amount[2] + "o"*amount[1])

def get_pos(number):
    line = "roygbv"
    return line[number % len(line)]

if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 2")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2_1:", solver2_1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))
