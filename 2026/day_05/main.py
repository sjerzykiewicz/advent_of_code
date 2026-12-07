import re
from itertools import product, chain


def just_add(curr, val):
    return curr * 10 + val

def just_multiply(curr, val):
    return curr * val

def just_divide(curr, val):
    return curr // val

def just_replace(curr, val_a, val_b):
    return int(str(curr).replace(val_a, val_b))

def just_oct(curr):
    return int(oct(curr)[2:])

def just_bksp(curr):
    return int(str(curr)[:-1] if curr > 9 else 0)


def parse_instruction(token):
    t = token.strip()
    if t.startswith("[") and t.endswith("]"):
        t = t[1:-1].strip()

    if t == "oct":
        return just_oct
    if t == "bksp":
        return just_bksp

    m = re.fullmatch(r"\*(\d+)", t)
    if m:
        val = int(m.group(1))
        return lambda curr, val=val: just_multiply(curr, val)

    m = re.fullmatch(r"/(\d+)", t)
    if m:
        val = int(m.group(1))
        return lambda curr, val=val: just_divide(curr, val)

    m = re.fullmatch(r"(\d+)->(\d+)", t)
    if m:
        val_a, val_b = m.group(1), m.group(2)
        return lambda curr, val_a=val_a, val_b=val_b: just_replace(curr, val_a, val_b)

    m = re.fullmatch(r"\d+", t)
    if m:
        val = int(t)
        return lambda curr, val=val: just_add(curr, val)

    raise ValueError(f"Nieznana instrukcja: {token}")

def main():
    instructions = []
    with open("input.txt", "r") as f:
        for line in f:
            instructions.extend(re.findall(r"\[[^\]]+\]", line))

    ins = [parse_instruction(instruction) for instruction in instructions]

    # Part 1
    all_combinations = list(chain.from_iterable(
        product(ins, repeat=n) for n in range(1, 4)
    ))
    result = set()
    for comb in all_combinations:
        val = 0
        for fun in comb:
            val = fun(val)
        result.add(val)

    print(sum(result))
    
    # Part 2
    MAX_VALUE = 9999

    seen = {0}
    frontier = {0}
    while frontier:
        new = set()
        for v in frontier:
            for f in ins:
                nv = f(v)
                if nv not in seen and abs(nv) <= MAX_VALUE:
                    new.add(nv)
        seen |= new
        frontier = new

    print(sum(seen))

    
if __name__ == "__main__":
    main()