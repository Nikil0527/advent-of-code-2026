from collections import Counter
from math import prod
from pathlib import Path


def part1(ids):
    counts = Counter(ids)
    return prod(n for n, _ in counts.most_common(3))

def part2(ids):
    counts = Counter(ids)
    return prod(n for n, _ in counts.most_common()[-3:])

def main():
    ids = [int(line) for line in open(Path(__file__).with_name("input1.txt"))]
    print("Part 1 Solution: " + str(part1(ids)))
    print("Part 2 Solution: " + str(part2(ids)))

if __name__ == "__main__":
    main()