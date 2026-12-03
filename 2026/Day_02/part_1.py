from pathlib import Path
from typing import Dict

from Day_02.const import DAY, INPUT_FILE_NAME
from Day_02.load_input import load_input
from utils.solve import test, solve

def get_waypoint_distance(waypoint_index: Dict[str, int], curr_color: str, next_color: str):
    distance = (waypoint_index[next_color] - waypoint_index[curr_color]) % len(waypoint_index)
    distance = len(waypoint_index) if distance == 0 else distance
    return distance

def solution(program: str, waypoint_pattern: str, start_color: str) -> int:
    waypoint_index = {color: index for index, color in enumerate(waypoint_pattern)}
    
    curr_color = start_color
    total_distance = 0
    for color in program:
        total_distance += get_waypoint_distance(waypoint_index, curr_color, color)
        curr_color = color

    return total_distance
        
def main():
    waypoint_pattern = "roygbv"
    start_color = "r"

    examples = [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35)
    ]
    for example_program, expected_answer in examples:
        test(expected_answer, solution, example_program, waypoint_pattern, start_color)

    program = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, program, waypoint_pattern, start_color)

if __name__ == "__main__":
    main()