from collections import defaultdict
from math import sqrt
import numpy as np

class lights_grid:
    def __init__(self):
        self.graph = defaultdict(set)
        self.corners = None
    
    def add_edge(self, u, v):
        self.graph[u].add(v)
        self.graph[v].add(u)
        
    def find_corners(self):
        self.corners = set(x for x, y in self.graph.items() if len(y) == 2)

def main():
    lights = lights_grid()
    with open("input.txt", "r") as f:
        for line in f:
            u, v_list = line.strip().split("-")
            v_list = v_list.split(",")
            for v in v_list:
                lights.add_edge(int(u), int(v))
    
        lights.find_corners()
        
    number_of_lights = len(lights.graph.keys())
    N = int(sqrt(number_of_lights) // 1)
    matrix = [[0 for _ in range(N)] for _ in range(N)]
    
    first_corner = list(lights.corners)[0]

    curr_light = first_corner
    seen = set()
    ids = {}

    for i in range(N):
        columns = range(N) if i % 2 == 0 else range(N - 1, -1, -1)
        for j in columns:
            if curr_light is None:
                break

            matrix[i][j] = curr_light
            seen.add(curr_light)
            ids[curr_light] = (i, j)

            if len(seen) == number_of_lights:
                curr_light = None
                break
            
            next_lights = [
                light for light in lights.graph[curr_light]
                if light not in seen
            ]

            if not next_lights:
                curr_light = None
                break
            
            if len(next_lights) == 1:
                curr_light = next_lights[0]
            
            elif i == 0:
                for light in next_lights:
                    light_edges = len(lights.graph[light])
                    if light_edges <= 3:
                        curr_light = light
                        break
            else:
                above = matrix[i-1][j + 1 if i % 2 == 0 else j - 1]
                curr_light = set(next_lights).intersection(lights.graph[above]).pop()
    # Part 1
    print(matrix[N//2][N//2])
    
    # Part 2
    A = [[ids[1][0], ids[1][1], 1],
        [ids[2][0], ids[2][1], 1],
        [ids[3][0], ids[3][1], 1]]
    bx = [47, 29, 56]
    by = [30, 59, 35]
    
    coef_x = np.linalg.solve(A, bx)
    coef_y = np.linalg.solve(A, by)
    print(coef_x, coef_y)
    
    find_x = coef_x @ [ids[2026][0], ids[2026][1], 1]
    find_y = coef_y @ [ids[2026][0], ids[2026][1], 1]

    print(find_x, find_y)


if __name__ == "__main__":
    main()