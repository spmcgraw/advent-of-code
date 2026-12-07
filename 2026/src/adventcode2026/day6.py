"""
Advent of Code 2026
Day 6: Obscured Airfield
https://adventofcode.com/2026/day/6
"""
from math import isqrt
from pathlib import Path
from time import perf_counter


def read_input_file(filepath: Path) -> str:
    return Path(filepath).read_text(encoding="utf-8").strip()

def parse_lights(text: str) -> dict[str, set[str]]:
    connections = {}
    for line in text.splitlines():
        light, rest = line.split("-")
        for other in rest.split(","):
            connections.setdefault(light, set()).add(other)
            connections.setdefault(other, set()).add(light)
    return connections

def distances_from(start: str, lights: dict[str, set[str]]) -> dict[str, int]:
    dist = {start: 0}
    frontier = [start]
    step = 0

    while frontier:
        step +=1
        next_frontier = []
        for light in frontier:
            for next in lights[light]:
                if next not in dist:
                    dist[next] = step
                    next_frontier.append(next)
        frontier = next_frontier
    return dist

def part1(text: str) -> int:
    lights = parse_lights(text)
    corners = [light for light, links in lights.items() if len(links) ==2]
    all_dist = [distances_from(corner, lights) for corner in corners]
    for light in lights:
        distances = {dist[light] for dist in all_dist}
        if len(distances) == 1:
            return int(light)

def grid_positions(lights: dict[str, set[str]]) -> dict[str, tuple[int, int]]:
    N = isqrt(len(lights))
    corners = [light for light, links in lights.items() if len(links) == 2]
    X = corners[0]
    dX = distances_from(X, lights)
    Y = next(corner for corner in corners if dX[corner] == N - 1)
    dY = distances_from(Y, lights)
    postitions = {}
    for light in lights:
        row = (dX[light] + dY[light] - (N-1)) // 2
        col = (dX[light] - dY[light] + (N-1)) // 2
        postitions[light] = (row, col)
    return postitions

def transform(p: tuple[int, int], swap: bool, sx: int, sy: int) -> tuple[int, int]:
    x, y = p
    if swap:
        x, y = y, x
    return (x * sx, y * sy)

def part2(text: str) -> tuple[int, int]:
    lights = parse_lights(text)
    pos = grid_positions(lights)
    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}
    for swap in (False, True):
        for sx in (1, -1):
            for sy in (1, -1):
                moved = {k: transform(pos[k], swap, sx, sy) for k in targets}

                dx = targets["1"][0] - moved["1"][0]
                dy = targets["1"][1] - moved["1"][1]

                if all(
                    moved[k][0] + dx == targets[k][0]
                    and moved[k][1] + dy == targets[k][1]
                    for k in targets
                ):
                    x, y = transform(pos["2026"], swap, sx, sy)
                    return (x + dx, y + dy)

    raise ValueError("No orientation matches the targets")

def main() -> None:
    DATA = Path(__file__).resolve().parents[2] / "data" / "day6" / "input.txt"
    
    start = perf_counter()
    text = read_input_file(DATA)

    part1_start = perf_counter()
    total1 = part1(text)

    part2_start = perf_counter()
    total2 = part2(text)

    end = perf_counter()

    print(f"Part 1 total: {total1} ({(part2_start - part1_start) * 1000:.4f} ms)")
    print(f"Part 2 total: {total2} ({(end - part2_start) * 1000:.4f} ms)")
    print(f"Whole run: {(end - start) * 1000:.4f} ms")

if __name__ == "__main__":
    main()