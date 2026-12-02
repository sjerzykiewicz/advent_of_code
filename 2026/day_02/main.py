from collections import Counter

def main():
    instructions = ""
    with open("input.txt", "r") as f:
        ids = []
        for line in f:
            instructions = line.strip()
    
    # instructions = "roygbvroygbvroygbv"
    
    path = "roygbv"
    distance = {
        (x, y): ((path.index(y) - path.index(x)) + 6) % 6 if x != y else 6 for x in path for y in path
    }
    current_ins = "r"
    travel_distance = 0
    for ins in instructions:
        travel_distance += distance[(current_ins, ins)]
        current_ins = ins
    
    # Part 1
    print(travel_distance)
    
    # Part 2
    counts = Counter(instructions)
    current_ins = "r"
    travel_distance = 0
    while counts[current_ins] >= 0:
        if counts[current_ins] <= 0:
            distances_from_curr = {x: distance[(current_ins, x)] for x in counts.keys() if counts[x] > 0}
            if not distances_from_curr:
                break
            furthest = sorted(distances_from_curr, key=lambda x: distances_from_curr[x], reverse=True)[0]
            travel_distance += distance[(current_ins, furthest)]
            current_ins = furthest
        else:
            travel_distance += 6
        counts[current_ins] -= 1
        

    print(travel_distance)
    

if __name__ == "__main__":
    main()