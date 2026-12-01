from collections import Counter
from math import prod

def main():
    with open("input.txt", "r") as f:
        ids = []
        for line in f:
            ids.append(int(line))
    
    counter = Counter(ids)
    
    most_common = sorted(counter, key=lambda x: counter[x], reverse=True)[:3]
    
    # Part 1
    print(prod(most_common))
    
    least_common = sorted(counter, key=lambda x: counter[x])[:3]
    
    # Part 1
    print(prod(least_common))



if __name__ == "__main__":
    main()