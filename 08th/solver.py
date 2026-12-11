import os
import math

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read().splitlines()

def solver1(input_test):
    seed = input_test[0].replace("Seed: ", "")
    start = int(input_test[1].replace("Password start: ", ""))
    length = int(input_test[2].replace("Password length: ", ""))

    min_len = start + length
    i = 0

    while len(seed) < min_len:
        seed = seed + seed[i:2*i+1][::-1]
        i += 1
    return seed[start-1: min_len-1]

def solver2(input_test):
    seed = input_test[0].replace("Seed: ", "")
    start = int(input_test[1].replace("Password start: ", "")) + 100000000000000
    length = int(input_test[2].replace("Password length: ", ""))

    def inv_gaus_sum(n):
        return math.ceil(max((-1+(1+8*n)**0.5)/2, (-1-(1+8*n)**0.5)/2))
    def  gaus_sum(n):
        return int((n*(n+1))/2)

    def get_copy_position(pos):
        offset = len(seed)
        if pos <= offset:
            return pos
        p = pos - offset
        x_ed_copy = inv_gaus_sum(p)
        #frame_start = gaus_sum(x_ed_copy-1)+1 + offset
        frame_end = gaus_sum(x_ed_copy) + offset
        og_frame_start = x_ed_copy
        #og_frame_end = 2*x_ed_copy-1
        return og_frame_start+(frame_end-pos)

    def get_og_position(pos):
        og_pos = get_copy_position(pos)
        while og_pos > len(seed):
            og_pos = get_copy_position(og_pos)
        return og_pos

    result = ""
    for i in range(length):
        result += seed[get_og_position(start+i)-1]

    return result
        
        
if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 8")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))