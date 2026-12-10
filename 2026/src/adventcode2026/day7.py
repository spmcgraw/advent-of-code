"""
Advent of Code 2026
Day 7: Lava Flows
https://adventofcode.com/2026/day/7
"""
from fractions import Fraction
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

def parse_statements(text: str) -> list[tuple]:
    statements = []
    for line in text.splitlines():
        words = line.split()
        if words[2] == "at":
            x, y = words[3].split(",")
            statements.append(("at", words[0], int(x), int(y)))
        elif words[2] == "between":
            statements.append(("between", words[0], words[3], words[5]))
        else:
            dx, dy = words[2].split(",")
            statements.append(("off", words[0], words[4], int(dx), int(dy)))
    return statements

def to_equation(stmt: tuple) -> tuple[dict, list]:
    if stmt[0] == "at":
        _, name, x, y = stmt
        row = {name: Fraction(1)}
        rhs = [Fraction(x), Fraction(y)]
    elif stmt[0] == "off":
        _, name, base, dx, dy = stmt
        row = {name: Fraction(1), base: Fraction(-1)}
        rhs = [Fraction(dx), Fraction(dy)]
    elif stmt[0] == "between":
        _, name, a, b = stmt
        row = {name: Fraction(2), a: Fraction(-1), b: Fraction(-1)}
        rhs = [Fraction(0), Fraction(0)]
    else:
        raise ValueError(f"Unknown statement: {stmt}")
    return row, rhs

def reduce(row: dict, rhs: list, pivots: dict) -> tuple[dict, list]:
    while True:
        hits = [name for name in row if name in pivots]
        if not hits:
            break

        name = hits[0]
        c = row[name]
        pivot_row, pivot_rhs = pivots[name]

        for loc, coef in pivot_row.items():
            row[loc] = row.get(loc, 0) - c *coef
            if row[loc] == 0:
                del row[loc]

        rhs = [rhs[0] - c * pivot_rhs[0], rhs[1] - c * pivot_rhs[1]]
    return row, rhs

def part2(text: str) -> str:
    # Step 1: Turn every statement into an equation
    equations = [to_equation(stmt) for stmt in parse_statements(text)]

    pivots = {}
    for row, rhs in equations:
        row, rhs = reduce(row, rhs, pivots)

        if not row:
            continue

        name = next(iter(row))
        c = row[name]
        row = {k: v / c for k, v in row.items()}
        rhs = [rhs[0] / c, rhs[1] / c]
        pivots[name] = (row, rhs)

    row, rhs = reduce({"X": Fraction(1)}, [Fraction(0), Fraction(0)], pivots)

    if row:
        raise ValueError("X not determined")
    x, y = -rhs[0], -rhs[1]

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

    print(f"Part 1 total: {total1} ({(part2_start - part1_start) * 1000:.4f} ms)")
    print(f"Part 2 total: {total2} ({(end - part2_start) * 1000:.4f} ms)")
    print(f"Whole run: {(end - start) * 1000:.4f} ms")

if __name__ == "__main__":
    main()