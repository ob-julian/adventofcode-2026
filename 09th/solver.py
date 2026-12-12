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

def print_grid(grid, hightlight = None):
    for i, g in enumerate(grid):
        # replace with unicode for better visualization
        print(("".join(g)).replace("J", "┘").replace("L", "└").replace("F", "┌").replace("7", "┐").replace("|", "│").replace("-", "─").replace(".", "·").replace("#", "█"))
        if hightlight is not None and i == hightlight[0]:
            print(" " * hightlight[1] + "^")
def exaust_kernal(grid):
    total = 0
    while True:
        changes = apply_kernal(grid)
        total += changes
        match changes:
            case -1:
                return -1
            case 0:
                return total


def apply_kernal(grid):
    changes = 0
    for x in range(1, len(grid)-1):
        for y in range(1, len(grid[x])-1):
            if grid[x][y] != ".":
                continue
            a = get_kernal_result(grid, (x, y))
            if a == -1:
                return -1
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

    if nu + nd + nr + nl > 2:
        return -1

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

    while True:
        changes, grid = all_one_step_lookahead(grid)
        if changes == 0:
            break
        print(". remaining:", len([x for row in grid for x in row if x == "."]))
    print_grid(grid)
    return get_price(grid)

def all_one_step_lookahead(grid):
    changes = 0
    for x in range(1, len(grid)-1):
        for y in range(1, len(grid[x])-1):
            change, grid = one_step_lookahead(grid, (x, y))
            
            changes += change
    return changes, grid

def one_step_lookahead(grid, pos):
    x, y = pos
    if grid[x][y] != ".":
        return False, grid
    d, u, r, l = grid[x+1][y], grid[x-1][y], grid[x][y+1], grid[x][y-1]
    freeSpaces = [x for x in [ d, u, r, l] if x == "." ]
    if len(freeSpaces) > 2:
        return False, grid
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
    viable_grid = []
    for part in possible_parts:
        c_grid = copy.deepcopy(grid)
        c_grid[x][y] = part
        changes = exaust_kernal(c_grid)
        match changes:
            case 0:
                viable_grid.append(c_grid)
                continue
            case -1:
                continue # unviable grid
        is_viable = True
        for offset in {(0,0), (1,0), (-1,0), (0,1), (0,-1)} - set(DIRECTIONS.get(part)):
            start = add_cord(pos, offset)
            if get_at_pos(grid, start) != "." and offset != (0, 0):
                continue
            end, steps = follow_line(c_grid, start)
            if end == start and steps != TRAVERSABLE_STEPS and steps != 0:
                is_viable = False
                break

        if is_viable:
            viable_grid.append(c_grid) # no loop
    if len(viable_grid) == 1:
        return True, viable_grid[0]
    return False, grid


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
        if steps > TRAVERSABLE_STEPS:
            return point, 1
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

    INPUT = file_reader(FILE)

    print("Advent of Code: Day 9")

    grid, s1 =  solver1(INPUT)
    print("Solution for Part 1:", s1)
    print_grid(grid)
    print("Solution for Part 2:", solver2(grid))
