def is_ok(line, k):
    group = {i:set() for i in range(k)}
    for i, char in enumerate(line):
        if char != "?":
            group[i%k].add(char)
    
    return not any(len(values) > 1 for values in group.values())


def is_ok_faster(line, k):
    group = [None] * k
    for i, char in enumerate(line):
        if char != "?":
            if group[i%k] == None:
                group[i%k] = char
            if group[i%k] != char:
                return False
    
    return True
        

def main():
    bar_codes = []
    with open("input.txt", "r") as f:
        for line in f:
            bar_codes.append(line.strip())
    
    # Part 1
    total = 0
    for bar_code in bar_codes:
        for k in range(1, len(bar_code) + 1):
            if is_ok(bar_code, k):
                total += k
                break
                
    print(total)
    
    # Part 2
    bar_code = "".join(bar_codes)
    for k in range(1, len(bar_code) + 1):
        if is_ok_faster(bar_code, k):
            print(k)
            break
    
if __name__ == "__main__":
    main()