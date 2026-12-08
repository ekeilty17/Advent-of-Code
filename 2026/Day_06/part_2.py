from pathlib import Path
from typing import Dict, Set, Tuple, TypeAlias
from statistics import mean
from itertools import permutations

from Day_06.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_06.load_input import load_input
from Day_06.part_1 import compute_adjacency_list, get_all_degrees, bfs
from utils.solve import test, solve

Coordinate: TypeAlias = Tuple[int, int]

def solve_2d_system(a1: int, a2: int, A: int, b1, b2: int, B: int) -> Tuple[int, int]:
    """
    Solving the system
        a1 * x1 + a2 * x2 = A
        b1 * x1 + b2 * x2 = B
    """
    det = a1 * b2 - a2 * b1

    if det == 0:
        return None, None
    
    x1 = (A * b2 - a2 * B) / det
    x2 = (a1 * B - b1 * A) / det

    # return x1, x2
    return int(x1), int(x2)

def compute_corner_coordinates(adj: Dict[int, Set[int]], known_coordinates: Dict[int, Coordinate], corners: Set[int]):
    """
    Assume corders are oriented like this
    - (a)
    |
    u2
    |
    - ........ (x)
    |           .
    u1          .
    |           .
    -  (b)      .         (c)
        |--v1---|----v2----|

    We can now use the distance formulas to compute the relative coordinates for x = (x1, x2)
    
    Using these systems of equations
        u1 + u2 = dist(a, b)
        u1 - u2 = dist(b, x) - dist(a, x)

        v1 + v2 = dist(b, c)
        v1 - v2 = dist(b, x) - dist(a, x)
    
    Now we can adjust our relative coordinate system to the coordinate system of x
        a = x + (-v1, u2)
        b = x + (-v1, -u1)
        c = x + (v2, -u1)
    """

    from_corners_sssp = {corner: bfs(adj, corner) for corner in corners}

    for a, b, c in permutations(corners, 3):

        corner_coordinates = set()

        A = from_corners_sssp[b][a]
        C = from_corners_sssp[b][c]

        for light, coordinate in known_coordinates.items():
            x1, x2 = coordinate

            # Distances from the known light to the three corners
            da = from_corners_sssp[a][light]
            db = from_corners_sssp[b][light]
            dc = from_corners_sssp[c][light]

            # Solve for u1 and u2
            u1, u2 = solve_2d_system(
                1, 1, A,
                1, -1, db - da
            )

            # Solve for v1 and v2
            v1, v2 = solve_2d_system(
                1, 1, C,
                1, -1, db - dc
            )

            if None in (u1, u2, v1, v2):
                continue

            # Translate the corners into the coordinate system
            # of the known light.
            corner_coordinates.add((
                (x1 - v1, x2 + u2),
                (x1 - v1, x2 - u1),
                (x1 + v2, x2 - u1),
            ))

        if len(corner_coordinates) == 1:
            return dict(zip((a, b, c), corner_coordinates.pop()))

    raise Exception("Could not find a permutation of corners which were consistent with the given coordinates.")
    

def get_all_coordinates_at_distance(coord: Coordinate, distance: int) -> Set[Coordinate]:
    x, y = coord

    return {
        (x + dx, y + dy) 
        for dx in range(-distance, distance+1)
        for dy in range(-distance, distance+1)
        if abs(dx) + abs(dy) == distance
    }

def triangulate(adj: Dict[int, Set[int]], known_coordinates: Dict[int, Coordinate], target_light: int) -> Set[Coordinate]:
    """
    Given a known coordinate and its distance to the target, we can draw "circle" using the Manhattan metric
    
    ................
    .......x........
    ......x.x.......
    .....x...x......
    ....x..o..x.....
    .....x...x......
    ......x.x.......
    .......x........
    ................

    This function computes the intersection of all "circles"
    """
    dist = bfs(adj, target_light)
    
    known_coordinate_circles = {
        light: get_all_coordinates_at_distance(known_coordinate, dist[light])
        for light, known_coordinate in known_coordinates.items()
    }

    # visualization for debugging
    # import numpy as np
    # from utils.display import display_np_str
    # grid = np.full((100, 100), '.', dtype='<U10')
    # for light, possible in known_coordinate_circles.items():
    #     for coord in possible:
    #         grid[coord] = str(light)
    # display_np_str(grid)

    return set.intersection(*known_coordinate_circles.values())


def solution(instruction_manual: Dict[int, Set[int]], known_coordinates: Dict[int, Coordinate], target_light: int) -> Coordinate:
    adj = compute_adjacency_list(instruction_manual)

    # This does not give a unique set of coordinates
    # possible_coordinates = triangulate(adj, known_coordinates, target_light)

    degrees = get_all_degrees(adj)
    corners = set([light for light, degree in degrees.items() if degree == 2])

    corner_coordinates = compute_corner_coordinates(adj, known_coordinates, corners)
    possible_coordinates = triangulate(adj, corner_coordinates, target_light)

    if len(possible_coordinates) == 0:
        raise Exception("Given coordinates are not consistent")
    if len(possible_coordinates) > 1:
        raise Exception("More than one possible coordinate, need more information")

    target_coordinate = possible_coordinates.pop()

    return target_coordinate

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