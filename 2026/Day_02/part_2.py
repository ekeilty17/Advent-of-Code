from pathlib import Path
from typing import List
from collections import Counter

from Day_02.const import DAY, INPUT_FILE_NAME
from Day_02.load_input import load_input
from Day_02.part_1 import get_waypoint_distance
from utils.solve import test, solve

def compute_optimial_program(program: str, color_preference_order: List[str]) -> str:
    optimial_program = ""

    color_counts = Counter(program)
    for color in color_preference_order:
        optimial_program += color * color_counts[color]

    return optimial_program

def solution(program: str, waypoint_pattern: str, start_color: str) -> int:
    waypoint_index = {color: index for index, color in enumerate(waypoint_pattern)}
    color_preference_order = list(sorted(
        waypoint_pattern, 
        key=lambda c: get_waypoint_distance(waypoint_index, start_color, c), 
        reverse=True
    ))
    color_counts = Counter(program)

    curr_color = start_color
    total_distance = 0
    for color in color_preference_order:
        if color not in color_counts:
            continue
        transition_distance = get_waypoint_distance(waypoint_index, curr_color, color)
        cycling_distance = len(waypoint_pattern) * (color_counts[color] - 1)
        total_distance += transition_distance + cycling_distance
        curr_color = color

    # not necessary for the solution, but easy to compute
    # optimial_program = compute_optimial_program(program, color_preference_order)

    return total_distance

def main():
    waypoint_pattern = "roygbv"
    start_color = "r"

    examples = [
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103)
    ]
    for example_program, expected_answer in examples:
        test(expected_answer, solution, example_program, waypoint_pattern, start_color)

    program = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, program, waypoint_pattern, start_color)

if __name__ == "__main__":
    main()