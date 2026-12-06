"""
Advent of Code 2026
Day 5: Rhythmic Factory
https://adventofcode.com/2026/day/5
"""

from pathlib import Path
from time import perf_counter


def read_input_file(filepath: Path) -> str:
    return Path(filepath).read_text(encoding="utf-8").strip()

def parse_buttons(input: str) -> list[str]:
    buttons = input.split()
    return [s.strip("[]") for s in buttons]

def press(value: int, button: str) -> int:
    if button == "oct":
        return int(format(value, 'o'))
    if button == "bksp":
        return value // 10
    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    return int(str(value) + button)

def part1(input: str) -> int:
    buttons = parse_buttons(input)
    seen = {0}
    current = {0}

    for _ in range(3):
        new = {press(value, button) for value in current for button in buttons}
        seen |= new
        current = new
    return sum(seen)

def part2(input: str) -> int:
    buttons = parse_buttons(input)
    seen = {0}
    current = {0}

    while current:
        new = {r for value in current for button in buttons
               if (r := press(value, button)) <= 9999}
        current = new - seen
        seen |= new
    return sum(seen)

def main() -> None:
    DATA = Path(__file__).resolve().parents[2] / "data" / "day5" / "input.txt"
    
    start = perf_counter()
    input = read_input_file(DATA)

    part1_start = perf_counter()
    total1 = part1(input)

    part2_start = perf_counter()
    total2 = part2(input)

    end = perf_counter()

    print(f"Part 1 total: {total1} ({(part2_start - part1_start) * 1000:.4f} ,s)")
    print(f"Part 2 total: {total2} ({(end - part2_start) * 1000:.4f} ms)")
    print(f"Whole run: {(end - start) * 1000:.4f} ms")

if __name__ == "__main__":
    main()