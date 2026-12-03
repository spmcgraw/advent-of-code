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
def part1() -> int:
    pass

# Part 2 - Rearrange program to be the longest possible route
def part2() -> str:
    pass


def main() -> None:
    sequence = read_input_file()

    print('Total distance: ', part1(sequence))
    print('Part 2 total distance: ', part1(part2(sequence)))

if __name__ == "__main__":
    main()