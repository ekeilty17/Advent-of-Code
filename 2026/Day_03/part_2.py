from pathlib import Path
from typing import Any, List, Tuple, TypeAlias

from Day_03.const import DAY, INPUT_FILE_NAME
from Day_03.const import EXAMPLE_INPUT_FILE_NAME_PART_2 as EXAMPLE_INPUT_FILE_NAME
from Day_03.load_input import load_input
from utils.solve import test, solve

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

def window_anchor(map: List[List[str]]) -> int:
    """
    Anchoring to the left corner (the `O`) and fix a side length. This defines a window
    ......
    .Oxxx.
    .xxxx.
    .xxxx.
    .xxxx.
    ......

    Now compute all rotated squares within that window
    ......    ......    ......
    .1..2.    ..1...    ...1..
    ......    ....2.    .4....
    ......    .4....    ....2.
    .4..3.    ...3..    ..3...
    ......    ......    ......
    """
    # Assuming the map is rectangular
    N, M = len(map), len(map[0])
    
    if N <= 1 or M <= 1:
        return 0

    num_squares = 0

    for i in range(N-1):
        for j in range(M-1):
            for s in range(1, min(N-i, M-j)):
                for offset in range(s):

                    # debugging
                    # tl = (i, j+offset)
                    # bl = (i+offset, j+s)
                    # tr = (i+s-offset, j)
                    # br = (i+s, j+s-offset)
                    # display_square(N, M, tl, tr, bl, br)

                    if "#" == map[i][j+offset] == map[i+offset][j+s] == map[i+s-offset][j] == map[i+s][j+s-offset]:
                        num_squares += 1

    return num_squares

def vertex_anchor(map):
    """
    Anchoring to the top left corner of a potiential square, and compute all squares rotated about that corner
    ........    ........    ........
    ....1..2    ....1...    ....1...
    ........    ......2.    ..4.....
    ........    ...4....    .....2..
    ....4..3    .....3..    ...3....
    ........    ........    ........

    Stopping once corner 4 is on the same line as corner 1 in order to avoid repeats
    """

    # Assuming the map is rectangular
    N, M = len(map), len(map[0])
    
    if N <= 1 or M <= 1:
        return 0

    num_squares = 0
    
    for i in range(N-1):
            for j in range(M):
                if map[i][j] != "#":
                    continue
                
                for s in range(1, N):
                    for offset in range(s+1):
                        # rotated too far
                        if i+s-offset <= i or j-offset < 0:
                            break

                        # Square out-of-bounds
                        if i+s >= N or i+offset >= N or i+s-offset >= N:
                            continue
                        if j+s-offset >= M:
                            continue

                        # debugging
                        # tl = (i, j)
                        # bl = (i+s-offset, j-offset)
                        # tr = (i+offset, j+s-offset)
                        # br = (i+s, j+s-2*offset)                  # br = bl + (tr - tl)
                        # display_square(N, M, tl, tr, bl, br)
                        
                        if map[i][j] == map[i+s-offset][j-offset] == map[i+offset][j+s-offset] == map[i+s][j+s-2*offset]:
                            num_squares += 1

    return num_squares

def solution(map: List[List[str]]) -> int:
    # return window_anchor(map)
    return vertex_anchor(map)       # only marginally faster, but should be much faster for sparse grids

def main():
    
    example_map = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 196
    test(expected_answer, solution, example_map)

    map = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, map)

if __name__ == "__main__":
    main()