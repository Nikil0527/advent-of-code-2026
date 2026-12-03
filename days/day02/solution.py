from pathlib import Path

def part1(program):
    colors = "roygbv"
    current = 0
    total = 0
    
    for c in program:
        target = colors.index(c)
        total += (target - current) % 6 or 6
        current = target
    return total

def part2(program):
    colors = "roygbv"
    counts = {c: program.count(c) for c in colors}
    current = 0
    total = 0

    for _ in program:
        nxt = max((c for c in colors if counts[c]),
                  key=lambda c: (colors.index(c) - current) % 6 or 6)
        target = colors.index(nxt)
        total += (target - current) % 6 or 6
        counts[nxt] -= 1
        current = target
    return total

def main():
    program = open(Path(__file__).with_name("input2.txt")).read().strip()
    print("Part 1 Solution: " + str(part1(program)))
    print("Part 2 Solution: " + str(part2(program)))

if __name__ == "__main__":
    main()