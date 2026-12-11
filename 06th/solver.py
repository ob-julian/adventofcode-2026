import os
import networkx as nx
import matplotlib.pyplot as plt


def file_reader(file_path):
    with open(os.path.join(os.path.dirname(__file__), file_path), 'r') as f:
        return f.read().splitlines()

def solver1(input_text):
    graph = nx.Graph()
    for line in input_text:
        a, x  = line.split("-")
        b = x.split(",")
        graph.add_edges_from([(int(a), int(x)) for x in b])

    while True:
        to_remove_1 = set()
        to_remove_2 = set()
        for node in graph.nodes:
            match graph.degree(node):
                case 1:
                    to_remove_1.add(node)
                case 2:
                    to_remove_2.add(node)
      
        if len(to_remove_2)%4 == 0:
            graph.remove_nodes_from(to_remove_2)
        if len(to_remove_1) == 4:
            graph.remove_nodes_from(to_remove_1)
        if len(graph) == 1:
            return int((str(graph.nodes())).replace("[","").replace("]",""))

def solver2(input_text):
    anchors = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    graph = nx.Graph()
    for line in input_text:
        a, x  = line.split("-")
        b = x.split(",")
        graph.add_edges_from([(int(a), int(x)) for x in b])
    
    sol_points = get_points(graph, anchors, 2026)
    if len(sol_points) == 1:
        return sol_points.pop()

    for node in graph.nodes:
        points = get_points(graph, anchors, node)
        if len(points) == 1:
            anchor_pos = points.pop()
            anchors[node] = anchor_pos
            sol_points = get_rest_points(graph, sol_points, anchor_pos, node, 2026)
            #print(sol_points)
            if len(sol_points) == 1:
                return sol_points.pop()

    print("Im over it")

def get_points(graph, anchors, node):
    dist = {i: nx.shortest_path_length(graph,i, node) for i in anchors}

    points = get_circle_set(anchors[list(anchors.keys())[0]], dist[list(anchors.keys())[0]])
    for i in anchors:
        if len(points) == 1:
            return points
        points = points.intersection(get_circle_set(anchors[i], dist[i]))

    return points
            
def get_circle_set(point, radius):
    x, y = point
    points = set()
    for x_d in range(-radius, radius+1):
        y_d = radius - abs(x_d)
        points.add((x + x_d, y + y_d))
        points.add((x + x_d, y - y_d))
    return points

def get_rest_points(graph, points, new_anchor, node, to):
    dist = nx.shortest_path_length(graph, node, to)
    return points.intersection(get_circle_set(new_anchor, dist))

if __name__ == "__main__":
    FILE = "input.txt"
    #FILE = "test.txt"

    INPUT = file_reader(FILE)
    print("Advent of Code: Day 6")

    print("Solution for Part 1:", solver1(INPUT))
    print("Solution for Part 2:", solver2(INPUT))
