def calc_dist(p1, p2):
    return (p2[0] - p1[0], p2[1] - p1[1])

def main():
    map = []
    with open("input.txt", "r") as f:
        for line in f:
            map.append([x for x in line.strip()])
    
    # Part 1    
    trees_coords = {(x, y): [z for z in range(y+1, len(map[0])) if map[x][z] == "#"] for x in range(len(map)) for y in range(len(map[x])) if map[x][y] == "#"}
    
    boxes = 0
    for left_corner, right_corners in trees_coords.items():
        if left_corner[0] == len(map)-1 or left_corner[1] == len(map[0])-1:
            continue 
        for right_corner in right_corners:
            dist = right_corner - left_corner[1]
            if (left_corner[0] + dist, left_corner[1]) in trees_coords.keys() and (left_corner[0] + dist, right_corner) in trees_coords.keys():
                boxes += 1

    print(boxes)
    
    # Part 2
    trees_coords = {(x, y): [(z1, z2) for z1 in range(x + 1, len(map)) for z2 in range(y + 1, len(map[0])) if map[z1][z2] == "#"] for x in range(len(map)) for y in range(len(map[x])) if map[x][y] == "#"}

    for left_corner, right_corners in trees_coords.items():
        if left_corner[0] == len(map)-1 or left_corner[1] == len(map[0])-1:
            continue 
        for right_corner in right_corners:
            move_down = right_corner[0] - left_corner[0]
            move_right = right_corner[1] - left_corner[1]
            if (left_corner[0] + move_right, left_corner[1] - move_down) in trees_coords.keys() and (right_corner[0] + move_right, right_corner[1] - move_down) in trees_coords.keys():
                boxes += 1
    print(boxes)
    
if __name__ == "__main__":
    main()