from math import isqrt

def main():
    with open("input.txt", "r") as f:
        lines = f.readlines()
        seed = lines[0].split(":")[1].strip()
        pass_start = int(lines[1].split(":")[1])
        pass_len = int(lines[2].split(":")[1])
    
    # Part 1
    
    print(seed, pass_start, pass_len)
    string = seed
    i = 0
    j = 1
    while len(string) <= pass_start + pass_len:
        to_add = string[i:j]
        string += to_add[::-1]
        i += 1
        j += 2
    
    print(string[pass_start-1:pass_start-1+pass_len])
    
    
    # Part 2
    pass_start += 100000000000000
    def char_at_pos(p):
        while p >= len(seed):
            m = p - len(seed)
            N = (1 + isqrt(1 + 8*m)) // 2
            start_N = len(seed) + N*(N-1)//2
            k = p - start_N
            p = 2*N - 2 - k
        return seed[p]
    
    result = "".join([char_at_pos(x) for x in range(pass_start-1, pass_start+pass_len-1)])
    print(result)
    
if __name__ == "__main__":
    main()