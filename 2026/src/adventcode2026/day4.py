"""
Advent of Code 2026
Day 4: Perilous Pier
https://adventofcode.com/2026/day/4
"""

from pathlib import Path


def read_input_file(filepath: Path) -> str:
    return Path(filepath).read_text(encoding="utf-8").strip()

def fits(barcode: str, p: int) -> bool:
    for start in range(p):
        group = barcode[start::p]
        set_group = set(group)
        set_group.discard("?")
        if len(set_group) > 1:
            return False
    return True


def min_instructions(barcode: str) -> int:
    # Step 6: Try p = 1, 2, 3 ... up to len(barcode)
    for p in range(1, len(barcode)+1):
        if fits(barcode, p):
            return p


def part1(barcodes: str) -> int:
    rows = barcodes.splitlines()
    return sum(min_instructions(row) for row in rows)

def part2(barcodes: str) -> int:
    # Step 1: Remove the newlines
    barcode = "".join(barcodes.splitlines())
    return min_instructions(barcode)


def main() -> None:
    DATA = Path(__file__).resolve().parents[2] / "data" / "day4" / "input.txt"
    barcodes = read_input_file(DATA)

    print('Total instructions: ', part1(barcodes))
    print('Part 2 total: ', part2(barcodes))

if __name__ == "__main__":
    main()