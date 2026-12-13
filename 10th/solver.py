import os
import networkx as nx
import matplotlib.pyplot as plt

class data:

    def __init__(self):
        self.starts = set()
        self.shelters = set()
        self.graph = nx.Graph()
        self.shortes_paths = []

    def add_start(self, start):
        self.starts.add(start)

    def add_shelter(self, shelter):
        self.shelters.add(shelter)

    def generate_shortes_paths(self):
        for shelter in self.shelters:
            shortes_paths = dict(nx.single_target_shortest_path_length(self.graph, shelter))
            self.shortes_paths.append([shortes_paths.get(robot, float("inf")) for robot in self.starts])

    def get_result1(self):
        self.generate_shortes_paths()
        result = 0
        for i in self.shortes_paths:
            result += min(i)
        return result 

def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read().splitlines()

def solver1(input_lines):
    graph = 0
    grids:list = []
    grids.append(data())
    line: str
    for i, line in enumerate(input_lines):
        if line.strip() == "":
            graph += 1
            grids.append(data())
            continue
        if line.replace("#", "").strip() == "":
            continue

        local_graph = grids[graph].graph
        for j in range(1, len(line)-1):
            point = line[j]
            if point != "#":
                right_n = line[j+1]
                if right_n != "#":
                    local_graph.add_edge((i,j), (i,j+1))
                under_n = input_lines[i+1][j]
                if under_n != "#":
                    local_graph.add_edge((i,j), (i+1,j))
                match point:
                    case "@":
                        grids[graph].add_start((i,j))
                    case "S":
                        grids[graph].add_shelter((i,j))

    result = 1
    for d in grids:
        result *= d.get_result1()
    return result



def solver2(input_lines):
    return

if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)

    print("Advent of Code: Day 10")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))
