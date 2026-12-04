"""
Advent of Code 2026
Day 3: Foggy Forest
https://adventofcode.com/2026/day/3
"""

from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "day3" / "input.txt"

def read_input_file(filepath: Path = DATA) -> str:
    return Path(filepath).read_text(encoding="utf-8").strip()

# Part 1 - Determine total distance travelled 
def part1(forest: str) -> int:
    squares = 0
    rows = forest.splitlines()

    trees = {(r, c) for r, row in enumerate(rows) for c, char in enumerate(row) if char == "#"}
    trees_list = sorted(trees)

    for i, first in enumerate(trees_list):
        for second in trees_list[i + 1:]:
            r1, c1 = first
            r2, c2 = second
            if r1 == r2:
                side_len = c2 - c1
                bottom_left = (r1 + side_len, c1)
                bottom_right = (r2 + side_len, c2)
                if bottom_left in trees and bottom_right in trees:
                    squares += 1
    return squares

# Part 2 - Rearrange program to be the longest possible route
def part2(forest: str) -> int:
    squares = 0
    rows = forest.splitlines()
    
    trees = {(r, c) for r, row in enumerate(rows) for c, char in enumerate(row) if char == "#"}
    trees_list = sorted(trees)

    for i, first in enumerate(trees_list):
        for second in trees_list[i + 1:]:
            r1, c1 = first
            r2, c2 = second
            dr = r2 - r1
            dc = c2 - c1
            third = (r1 - dc, c1 + dr)
            fourth = (r2 - dc, c2 + dr)
            if third in trees and fourth in trees:
                squares += 1
    return squares // 2


def main() -> None:
    forest = read_input_file()

    print('Total squares ', part1(forest))
    print('Part 2 ', part2(forest))

if __name__ == "__main__":
    main()