"""
Advent of Code 2026
Day 4: Perilous Pier
https://adventofcode.com/2026/day/4
"""

from pathlib import Path
from time import perf_counter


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
    
    start = perf_counter()
    barcodes = read_input_file(DATA)

    part1_start = perf_counter()
    total1 = part1(barcodes)

    part2_start = perf_counter()
    total2 = part2(barcodes)

    end = perf_counter()

    print(f"Total instructions: {total1} ({part2_start - part1_start:.4f} s)")
    print(f"Part 2 total: {total2} ({end - part2_start:.4f} s)")
    print(f"Whole run: {end - start:.4f} s")

if __name__ == "__main__":
    main()