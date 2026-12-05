"""
Advent of Code 2026
Day 5: Rhythmic Factory
https://adventofcode.com/2026/day/5
"""

from pathlib import Path
from time import perf_counter


def read_input_file(filepath: Path) -> str:
    return Path(filepath).read_text(encoding="utf-8").strip()

def part1(input: str) -> int:
    pass
def part2(input: str) -> int:
    pass

def main() -> None:
    DATA = Path(__file__).resolve().parents[2] / "data" / "day5" / "input.txt"
    
    start = perf_counter()
    input = read_input_file(DATA)

    part1_start = perf_counter()
    total1 = part1(input)

    part2_start = perf_counter()
    total2 = part2(input)

    end = perf_counter()

    print(f"Part 1 total: {total1} ({(part2_start - part1_start) * 1000:.4f} s)")
    print(f"Part 2 total: {total2} ({(end - part2_start) * 1000:.4f} s)")
    print(f"Whole run: {(end - start) * 1000:.4f} s")

if __name__ == "__main__":
    main()