"""
Advent of Code 2026
Day 2: Fulminating Farmland
https://adventofcode.com/2026/day/2
"""

from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "day2" / "input.txt"

COLORS = ('r', 'o', 'y', 'g', 'b', 'v')
COLOR_IDX = {color: i for i, color in enumerate(COLORS)} # Enumerate colors
SORTED_ORDER = ('r', 'v', 'b', 'g', 'y', 'o')

def read_input_file(filepath: Path = DATA) -> str:
    return Path(filepath).read_text(encoding="utf-8").strip()

# Part 1 - Determine total distance travelled 
def part1(sequence: str, start: str = "r") -> int:
    current = start
    total_distance = 0
    
    for color in sequence:
        to_color = COLOR_IDX[color]
        from_color = COLOR_IDX[current]
        distance = ((to_color - from_color - 1) % 6) + 1
        total_distance += distance
        current = color
    return total_distance

# Part 2 - Rearrange program to be the longest possible route
def part2(sequence: str) -> str:
    return "".join(sorted(sequence, key=SORTED_ORDER.index))


def main() -> None:
    sequence = read_input_file()

    print('Total distance: ', part1(sequence))
    print('Part 2 total distance: ', part1(part2(sequence)))

if __name__ == "__main__":
    main()