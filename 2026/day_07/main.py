import matplotlib.pyplot as plt

def main():
    location_instructions = {}
    known_points = set()
    with open("input.txt", "r") as f:
        for line in f:
            line_splitted = line.strip().split()
            if 'at' in line_splitted:
                pos = line_splitted[3].split(",")
                location_instructions[line_splitted[0]] = (int(pos[0]), int(pos[1]))
                known_points.add(line_splitted[0])
            if 'from' in line_splitted:
                pos = line_splitted[2].split(",")
                location_instructions[line_splitted[0]] = (line_splitted[4], int(pos[0]), int(pos[1]))
            if 'between' in line_splitted:
                location_instructions[line_splitted[0]] = (line_splitted[3], line_splitted[5])
                    
    def resolve(point):
        if point not in location_instructions.keys():
            return None
        
        tup = location_instructions[point]
        
        if len(tup) == 3:
            try:
                x, y = resolve(tup[0])
                known_points.add(point)
                location_instructions[point] = (x + tup[1], y + tup[2])
                return (x + tup[1], y + tup[2])
            except TypeError:
                return None
        if all(isinstance(x, str) for x in tup):
            try:
                x1, y1 = resolve(tup[0])
                x2, y2 = resolve(tup[1])
                known_points.add(point)
                location_instructions[point] = ((x1 + x2) // 2, (y1 + y2) // 2)
                return ((x1 + x2) // 2, (y1 + y2) // 2)
            except TypeError:
                return None
        known_points.add(point)
        return tup
    
    # Part 1
    result = resolve("SHOVEL")
    print(result)
    
    # Part 2
    import sympy as sp
    
    eqs = []
    syms = {}
    
    def S(name):
        if name not in syms:
            syms[name] = sp.Symbol(name)
        return syms[name]
    
    with open("input.txt", "r") as f:
        for line in f:
            line_splitted = line.strip().split()
            if 'at' in line_splitted:
                pos = line_splitted[3].split(",")
                eqs.append(S(line_splitted[0]) - sp.Integer(pos[0]) - sp.I*sp.Integer(pos[1]))
            if 'from' in line_splitted:
                pos = line_splitted[2].split(",")
                eqs.append(S(line_splitted[0]) - S(line_splitted[4]) - sp.Integer(pos[0]) - sp.I*sp.Integer(pos[1]))
            if 'between' in line_splitted:
                eqs.append(2*S(line_splitted[0]) - S(line_splitted[3]) - S(line_splitted[5]))
    sol = sp.solve(eqs, list(syms.values()), dict=True)
    print(sol[0][S("X")])
    
if __name__ == "__main__":
    main()