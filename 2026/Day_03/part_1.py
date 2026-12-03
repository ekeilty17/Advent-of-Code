from pathlib import Path
from typing import List, Set, Tuple, Any, TypeAlias

from Day_03.const import DAY, INPUT_FILE_NAME
from Day_03.const import EXAMPLE_INPUT_FILE_NAME_PART_1 as EXAMPLE_INPUT_FILE_NAME
from Day_03.load_input import load_input
from utils.solve import test, solve

Coordinate: TypeAlias = Tuple[int, int]

def coord_get(grid: List[List[Any]], coord: Coordinate) -> Any:
        return grid[coord[0]][coord[1]]
def coord_set(grid: List[List[Any]], coord: Coordinate, value: Any) -> None:
    grid[coord[0]][coord[1]] = value

def display_square(N, M, coord1, coord2, coord3, coord4) -> None:
    grid = [["." for _ in range(M)] for _ in range(N)]
    coord_set(grid, coord1, "1")
    coord_set(grid, coord2, "2")
    coord_set(grid, coord3, "3")
    coord_set(grid, coord4, "4")
    print()
    print("\n".join(["".join(row) for row in grid]))
    print()
    input("Enter for next: ")

def compute_sparse_representation(map: List[List[str]]) -> Set[Coordinate]:
    map_indices = set([])
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == "#":
                map_indices.add((i, j))
    return map_indices

def brute_force(map: List[List[str]]) -> int:
    # Assuming the map is rectangular
    N, M = len(map), len(map[0])
    
    if N <= 1 or M <= 1:
        return 0
    
    num_squares = 0

    for i in range(N-1):
        for j in range(M-1):
            # anchor to top left corner of the square
            if map[i][j] != "#":
                continue

            # loop over all side lengths
            for s in range(1, min(N-i, M-j)):

                # debugging
                # tl = (i, j)
                # bl = (i+s, j)
                # tr = (i, j+s)
                # br = (i+s, j+s)
                # display_square(N, M, tl, tr, bl, br)
                
                if map[i][j] == map[i+s][j] == map[i][j+s] == map[i+s][j+s]:
                    num_squares += 1

    return num_squares

def solution(map: List[List[str]]) -> int:
    return brute_force(map)

def main():
    
    example_map = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 30
    test(expected_answer, solution, example_map)

    map = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, map)

if __name__ == "__main__":
    main()