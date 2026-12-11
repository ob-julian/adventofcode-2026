import os
import copy

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read().splitlines()

def solver1(input_test):
    global TRAVERSABLE_STEPS
    TRAVERSABLE_STEPS = (len(input_test)) * (len(input_test[0])) - len([x for row in input_test for x in row if x == "#"])
    grid = [list("#"*(len(input_test[0])+2))]
    for line in input_test:
        grid.append(list(("#" + line + "#")))
    grid.append(list("#"*(len(input_test[0])+2)))
    exaust_kernal(grid)
    return grid, get_price(grid)

def print_grid(grid):
    print("---")
    for g in grid:
        # replace with unicode for better visualization
        print(("".join(g)).replace("J", "┘").replace("L", "└").replace("F", "┌").replace("7", "┐").replace("|", "│").replace("-", "─").replace(".", "·").replace("#", "█"))


def exaust_kernal(grid):
    while apply_kernal(grid) != 0:
        continue

def apply_kernal(grid):
    changes = 0
    for x in range(1, len(grid)-1):
        for y in range(1, len(grid[x])-1):
            a = get_kernal_result(grid, (x, y))
            if a != "." and grid[x][y] == ".":
                changes += 1
                grid[x][y] = a
    return changes


def get_kernal_result(grid, pos):
    x, y = pos
    if grid[x][y] != ".":
        return "."
    d, u, r, l = grid[x+1][y], grid[x-1][y], grid[x][y+1], grid[x][y-1]
    cd = connect_down(d)
    cu = connect_up(u)
    cr = connect_right(r)
    cl = connect_left(l)
    nd = not_connect_down(d)
    nu = not_connect_up(u)
    nr = not_connect_right(r)
    nl = not_connect_left(l)

    if (cu and cd) or (nl and nr):
        return "|"
    if (cu and cr) or (nd and nl):
        return "L"
    if (cu and cl) or (nd and nr):
        return "J"
    if (cd and cr) or (nu and nl):
        return "F"
    if (cd and cl) or (nu and nr):
        return "7"
    if (cl and cr) or (nu and nd):
        return "-"
    return "."


def connect_up(trace):
    return trace in ("F", "7", "|")

def connect_down(trace):
    return trace in ("L", "J", "|")

def connect_right(trace):
    return trace in ("7", "J", "-")

def connect_left(trace):
    return trace in ("F", "L", "-")


def not_connect_up(trace):
    return trace in ("#", "L", "J", "-")

def not_connect_down(trace):
    return trace in ("#", "F", "7", "-")

def not_connect_right(trace):
    return trace in ("#", "F", "L", "|")

def not_connect_left(trace):
    return trace in ("#", "7", "J", "|")

PRICE_LIST = {
    "|" : 2,
    "-" : 3,
    "F" : 5,
    "7" : 7,
    "L" : 11,
    "J" : 13
}
def get_base_price(part):
    return PRICE_LIST[part] if part in PRICE_LIST else 0

def get_price(grid, offset=1):
    total = 0
    for x in range(offset, len(grid)-offset):
        for y in range(offset, len(grid[x])-offset):
            total += get_base_price(grid[x][y]) * (1 + x-offset + 1000*(y-offset))
    return total

TRAVERSABLE_STEPS = 0
def solver2(grid):

    #print_grid(grid)
    while all_one_step_lookahead(grid) != 0:
        print(". remaining:", len([x for row in grid for x in row if x == "."]))
        #print_grid(grid)
        continue
    #print_grid(grid)
    return get_price(grid)

def all_one_step_lookahead(grid):
    changes = 0
    for x in range(1, len(grid)-1):
        for y in range(1, len(grid[x])-1):
            changes += one_step_lookahead(grid, (x, y))
    #print("Changes:", changes)
    return changes


def one_step_lookahead(grid, pos):
    x, y = pos
    if grid[x][y] != ".":
        return False
    d, u, r, l = grid[x+1][y], grid[x-1][y], grid[x][y+1], grid[x][y-1]
    freeSpaces = [x for x in [ d, u, r, l] if x == "." ]
    if len(freeSpaces) > 2:
        return False
    cd = connect_down(d)
    cu = connect_up(u)
    cr = connect_right(r)
    cl = connect_left(l)
    nd = not_connect_down(d)
    nu = not_connect_up(u)
    nr = not_connect_right(r)
    nl = not_connect_left(l)
    cF = (cd or cr) and (nu or nl)
    cSeven = (cd or cl) and (nu or nr)
    cL = (cu or cr) and (nd or nl)
    cJ = (cu or cl) and (nd or nr)
    cMinus = (cl or cr) and (nu or nd)
    cVert = (cu or cd) and (nl or nr)
    possible_parts = [x[0] for x in [("|", cVert), ("-", cMinus), ("F", cF), ("7", cSeven), ("L", cL), ("J", cJ)] if x[1]]
    #print("Possible parts for", pos, ":", possible_parts)
    viable = []
    for part in possible_parts:
        c_grid = copy.deepcopy(grid)
        c_grid[x][y] = part
        changes = apply_kernal(c_grid)
        if changes == 0:
            #print("no change for ", part)
            continue # inconclusice
        exaust_kernal(c_grid)

        is_viable = True
        for offset in ([x[1] for x in [(".", (0,0)), (r, (1,0)), (l, (-1,0)), (d, (0,1)), (u, (0,-1))] if x[0] == "."]):
            if not is_viable:
                break
            start = add_cord(pos, offset)
            if get_at_pos(grid, start) != ".":
                continue
            end, steps = follow_line(c_grid, start)
            if end == start and steps != TRAVERSABLE_STEPS:
                #print("loop ", part, " steps: ", steps, " sie: ",TRAVERSABLE_STEPS )
                is_viable = False
                exit # resulted in loop

        if is_viable:    
            viable.append(part) # did sth to the grid and no loop
    #print("Viable parts for", pos, ":", viable)
    if len(viable) == 1:
        grid[x][y] = viable[0] 
        exaust_kernal(grid) # do as much changes befor returning
        return True
    return False


DIRECTIONS = {
    "|" : ( (1,0), (-1,0)),
    "-" : ( (0,1), (0,-1)),
    "F" : ( (1,0), (0,1)),
    "7" : ( (1,0), (0,-1)),
    "L" : ( (-1,0), (0,1)),
    "J" : ( (-1,0), (0,-1)),
}

def follow_line(grid, start):
    steps = 0
    point = start
    privious_step = DIRECTIONS.get(get_at_pos(grid, point))
    if privious_step is None:
        return point, steps
    if get_at_pos(grid, add_cord(point, privious_step[0])) == ".":
        privious_step = privious_step[1]
    else:
        privious_step = privious_step[0]
    while True:
        point = add_cord(point, privious_step)
        steps += 1
        if point == start:
            return start, steps
        next_steps = DIRECTIONS.get(get_at_pos(grid, point))
        if next_steps is None:
            return point, steps
        privious_step = remove_last_step(next_steps, privious_step)

def get_at_pos(grid, pos):
    return grid[pos[0]][pos[1]]

def add_cord(c1, c2):
    return (c1[0]+c2[0],c1[1]+c2[1])

def remove_last_step(next, last):
    if next[0][0] == -last[0] and next[0][1] == -last[1]:
        return next[1]
    return next[0]


if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"
    #x = [["-", "7", "-"],
    #     [".", ".", "|"],
    #     [".", ".", "."]]
    #print(one_step_lookahead(x, (1, 1)))
    #exit()
    INPUT = file_reader(FILE)
    print("Advent of Code: Day 9")
    grid, s1 =  solver1(INPUT)
    print("Solution for Part 1:", s1)
    print("Solution for Part 2:", solver2(grid))
