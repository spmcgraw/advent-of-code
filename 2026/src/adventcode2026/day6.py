"""
Advent of Code 2026
Day 6: Obscured Airfield
https://adventofcode.com/2026/day/6
"""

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

def part2(text: str) -> int:
    pass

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