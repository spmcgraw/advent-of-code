"""
Advent of Code 2026
Day 2: Fulminating Farmland
https://adventofcode.com/2026/day/2
"""

from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "day2" / "input.txt"
# Define lenghts between colors

# Read input.txt
def read_input_file(filepath: Path = DATA) -> str:
    return Path(filepath).read_text(encoding="utf-8").strip()

# Part 1 - Determine distance travel

def main() -> None:
    print(read_input_file())

if __name__ == "__main__":
    main()