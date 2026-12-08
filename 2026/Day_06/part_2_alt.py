from pathlib import Path
from typing import Dict, Set, Tuple, TypeAlias
from statistics import mean
from itertools import permutations

from Day_06.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_06.load_input import load_input
from Day_06.part_1 import compute_adjacency_list, get_all_degrees, bfs
from Day_06.part_2 import Coordinate, get_all_coordinates_at_distance, triangulate
from utils.solve import test, solve


def solution(instruction_manual: Dict[int, Set[int]], known_coordinates: Dict[int, Coordinate], target_light: int) -> Coordinate:
    adj = compute_adjacency_list(instruction_manual)
    target_sssp = bfs(adj, target_light)

    unknown_lights = set(adj.keys()) - set(known_coordinates.keys()) - set([target_light])

    possible_target_coordinates = triangulate(adj, known_coordinates, target_light)
    while len(possible_target_coordinates) > 1:
        new_unknown_light = unknown_lights.pop()
        possible_new_light_coordinates = triangulate(adj, known_coordinates, new_unknown_light)

        if len(possible_new_light_coordinates) == 1:
            known_coordinates[new_unknown_light] = possible_new_light_coordinates.pop()
            possible_coordinates = get_all_coordinates_at_distance(known_coordinates[new_unknown_light], target_sssp[new_unknown_light])
            possible_target_coordinates = possible_target_coordinates.intersection(possible_coordinates)
        
    return possible_target_coordinates.pop()

def main():

    example_known_coordinates = {
        1: (11,20),
        2: (10,22),
        3: (12,20),
    }
    example_target_light = 7
    example_instruction_manual = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = (12,22)
    test(expected_answer, solution, example_instruction_manual, example_known_coordinates, example_target_light)

    known_coordinates = {
        1: (47,30),
        2: (29,59),
        3: (56,35),
    }
    target_light = 2026
    instruction_manual = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, instruction_manual, known_coordinates, target_light)

if __name__ == "__main__":
    main()