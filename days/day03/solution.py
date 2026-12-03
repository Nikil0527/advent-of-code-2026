from pathlib import Path

def part1(grid):
    trees = set()
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "#":
                trees.add((r, c))
    rows = len(grid)
    cols = len(grid[0])
    count = 0
    for r, c in trees:
        for s in range(1, min(rows - r, cols - c)):
            if (r, c+s) in trees and (r+s, c) in trees and (r+s, c+s) in trees:
                count += 1
    return count

def part2(grid):
    trees = set()
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "#":
                trees.add((r, c))

    pts = list(trees)
    count = 0
    
    for i in range(len(pts)):
        ar, ac = pts[i]
        for j in range(i + 1, len(pts)):
            br, bc = pts[j]
            sr, sc = ar + br, ac + bc
            dr, dc = br - ar, bc - ac
            if (sr - dc) % 2 or (sc + dr) % 2:
                continue
            p = ((sr - dc) // 2, (sc + dr) // 2)
            q = ((sr + dc) // 2, (sc - dr) // 2)
            if p in trees and q in trees:
                count += 1
    return count // 2

def main():
    grid = open(Path(__file__).with_name("input3.txt")).read().split()
    print("Part 1 Solution: " + str(part1(grid)))
    print("Part 2 Solution: " + str(part2(grid)))

if __name__ == "__main__":
    main()
