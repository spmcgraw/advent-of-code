"""
Advent of Code 2026
Day 7: Lava Flows
https://adventofcode.com/2026/day/7
"""

from pathlib import Path
from time import perf_counter


def read_input_file(filepath: Path) -> str:
    return Path(filepath).read_text(encoding="utf-8").strip()

def parse_instructions(text: str):
    fixed = {}
    offsets = {}
    between = {}
    for line in text.splitlines():
        words = line.split()
        if words[2] == "at":
            x, y = words[3].split(",")
            fixed[words[0]] = (int(x), int(y))
        elif words[2] == "between":
            between[words[0]] = (words[3], words[5])
        else:
            dx, dy = words[2].split(",")
            offsets[words[0]] = (words[4], int(dx), int(dy))
    return fixed, offsets, between

def locate(name: str, fixed, offsets, between, cache) -> tuple[int, int]:
    if name in cache:
        return cache[name]
    elif name in fixed:
        answer = fixed[name]
    elif name in offsets:
        base, dx, dy = offsets[name]
        x, y = locate(base, fixed, offsets, between, cache)
        answer = (x + dx, y + dy)
    else:
        a, b = between[name]
        xa, ya = locate(a, fixed, offsets, between, cache)
        xb, yb = locate(b, fixed, offsets, between, cache)
        answer = ((xa + xb) // 2, (ya + yb) // 2)

    cache[name] = answer
    return answer

def part1(input: str) -> int:
    fixed, offsets, between = parse_instructions(input)
    x, y = locate("SHOVEL", fixed, offsets, between, {})
    return f"{x},{y}"

def part2(input: str) -> int:
    fixed, offsets, between = parse_instructions(input)
    x, y = locate("X", fixed, offsets, between, {})
    return f"{x},{y}"

def main() -> None:
    DATA = Path(__file__).resolve().parents[2] / "data" / "day7" / "input.txt"
    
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