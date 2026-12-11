import os
from sympy import symbols, Eq, linsolve, Matrix

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read().splitlines()

def solver1(input_text, value="SHOVEL"):
    points = dict()
    rest_between = list()
    rest_from = list()
    line: str

    def calc_between(p1, p2):
        x1, y1 = p1
        x2, y2 = p2
        def calc(a, b):
            return int((a+b)/2)
        return (calc(x1,x2), calc(y1,y2))

    def calc_together(p1, p2, fun):
        x1, y1 = p1
        x2, y2 = p2
        return (fun(x1,x2), fun(y1,y2))

    def calc_diff(mid, outer):
        return tuple(2*x-y for x, y in zip(points[mid], points[outer]))

    def point_exists(p):
        return points.get(p) is not None

    for line in input_text:
        if line.find("is at") != -1:
            points.update([line.split(" is at ")])
        elif line.find("is between") != -1:
            parts = line.split(" is between ")
            rest_between.append((parts[0], parts[1].split(" and ")))
        else:
            parts = line.split(" is ")
            rest_from.append((parts[0], parts[1].split(" from ")))

    for point, cords in points.items():
        points[point] = to_point(cords)

    size = 0

    while points.get(value) is None:
        for rpoint, args in rest_between:
            ap1, ap2 = args
            if all(point_exists(arg) for arg in args):
                points[rpoint] = calc_between(*(points[arg] for arg in args))
            if point_exists(rpoint) and point_exists(ap1):
                points[ap2] = calc_diff(rpoint, ap1)
            if point_exists(rpoint) and point_exists(ap2):
                points[ap1] = calc_diff(rpoint, ap2)
        for rpoint, args in rest_from:
            rp1, rp2 = args
            if point_exists(rp2):
                points[rpoint] = calc_together(to_point(rp1), points.get(rp2), lambda x, y: x + y)
            if point_exists(rpoint):
                points[rp2] = calc_together(to_point(rp1), points.get(rpoint), lambda x, y: y - x )

        if len(points) == size:
            # try inferring missed point
            dup = dict() # key: point: offset
            for rpoint, args in rest_from:
                arg0, arg1 = args
                arg0 = to_point(arg0)
                if dup.get((rpoint, arg0)) is None:
                    dup[(rpoint, arg0)] = [arg1]
                else:
                    dup[(rpoint, arg0)].append(arg1)

                arg0 = tuple(-a for a in arg0)
                if dup.get((args[1], arg0)) is None:
                    dup[(args[1], arg0)] = [rpoint]
                else:
                    dup[(args[1], arg0)].append(rpoint)

            for _, poi in dup.items():
                if len(poi) > 1:
                    exists = None
                    for p in poi:
                        if point_exists(p):
                            exists = p
                    if exists is not None:
                        for p in poi:
                            if not point_exists(p):
                                print(f"inferring {p} from {exists}")
                                points[p] = points[exists]

            if len(points) == size:
                print(points.keys())
                raise Exception("No solution found", size)
            else:
                print("inferance worked")
        size = len(points)

    return points[value]

def to_point(cords):
    return tuple(int(c) for c in cords.split(","))



def solver2(input_text):
    symbols_dict = dict() 
    equations = []

    def get_symbol(symb):
        if symbols_dict.get(symb) is None:
            symbols_dict[symb] = (symbols(symb + "_x"), symbols(symb + "_y"))
        return symbols_dict[symb]

    for line in input_text:
        if line.find("is at") != -1:
            a, cords = line.split(" is at ")
            a , cords= get_symbol(a), to_point(cords)
            equations.append(Eq(a[0], cords[0]))
            equations.append(Eq(a[1], cords[1]))
        elif line.find("is between") != -1:
            a, rest = line.split(" is between ")
            b, c = rest.split(" and ")
            a, b, c = [get_symbol(x) for x in (a,b,c)]
            equations.append(Eq(2*a[0]-b[0]-c[0], 0))
            equations.append(Eq(2*a[1]-b[1]-c[1], 0))
        else:
            a, rest = line.split(" is ")
            b, c = rest.split(" from ")
            a, c = [get_symbol(x) for x in (a,c)]
            b  = to_point(b)
            equations.append(Eq(c[0]+b[0], a[0]))
            equations.append(Eq(c[1]+b[1], a[1]))

    unknowns = [element for tup in symbols_dict.values() for element in tup]
    (solution,) = linsolve(equations, unknowns)
    want = get_symbol("X")
    res = dict(zip(unknowns, solution))
    return (res[want[0]], res[want[1]])

if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 7")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))