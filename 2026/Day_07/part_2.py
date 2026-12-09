from pathlib import Path
from typing import List, Set, Dict, Tuple, TypeAlias
import numpy as np
import numpy.typing as npt

from Day_07.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_07.load_input import load_input, Instruction
from Day_07.part_1 import Coordinate
from utils.solve import test, solve

OneHotVector: TypeAlias = npt.NDArray[np.int_]

def get_all_locations(instructions: List[Instruction]) -> Set[str]:
    locations = set()
    for instruction in instructions:
        locations.add(instruction["location"])

        instr_type = instruction["type"]
        if instr_type == "from":
            locations.add(instruction["reference_location"])
        elif instr_type == "between":
            locations.update(instruction["reference_locations"])

    return locations

def get_one_hot_encoding(variables: List[str]) -> Dict[str, OneHotVector]:
    I = np.eye(len(variables), dtype=int)
    return {variable: I[i, :] for i, variable in enumerate(variables)}

def get_one_hot_index(one_hot_vector) -> int:
    return np.where(one_hot_vector == 1)[0][0]

def build_matrix_system(instructions: List[Instruction], one_hot_encoding_map:  Dict[str, OneHotVector]) -> Tuple[npt.NDArray[np.float64], npt.NDArray[np.float64], npt.NDArray[np.float64]]:
    """
    Converts instructions into matrix equations, M * v = b
    and we separate out the x coordinate form the y coordinate and solve separately
    e.g.
        A is at 10606,13707
            Ax = 10606
            Ay = 13707
        
        B is +17,-161 from A
            Bx - Ax = 17
            By - Ay = -161
        
        C is between A and B
            Ax + Bx - 2*Cx = 0
            Ay + By - 2*Cy = 0
    """


    M = np.empty((len(instructions), len(one_hot_encoding_map)))
    bx = np.zeros(len(instructions))
    by = np.zeros(len(instructions))

    for i, instruction in enumerate(instructions):
        location = instruction["location"]
        loc_vector = one_hot_encoding_map[location]

        instr_type = instruction["type"]
        if instr_type == "at":
            x, y = instruction["coordinate"]
            bx[i], by[i] = x, y
            M[i,:] = loc_vector

        elif instr_type == "from":
            dx, dy = instruction["displacement"]
            ref_loc_vector = one_hot_encoding_map[instruction["reference_location"]]

            bx[i], by[i] = dx, dy
            M[i,:] = loc_vector - ref_loc_vector

        elif instr_type == "between":
            ref_location_1, ref_location_2 = instruction["reference_locations"]
            ref_loc_vector_1 = one_hot_encoding_map[ref_location_1]
            ref_loc_vector_2 = one_hot_encoding_map[ref_location_2]

            M[i,:] = ref_loc_vector_1 + ref_loc_vector_2 - 2 * loc_vector

        else:
            raise ValueError(f"Uknown instruction type '{instr_type}'")

    return M, bx, by

def solution(instructions: List[Instruction], target_location: str) -> Coordinate:
    all_locations = get_all_locations(instructions)
    one_hot_encoding_map = get_one_hot_encoding(all_locations)

    M, bx, by = build_matrix_system(instructions, one_hot_encoding_map)

    X, residuals, rank, s = np.linalg.lstsq(M, bx, rcond=None)
    Y, residuals, rank, s = np.linalg.lstsq(M, by, rcond=None)

    # See full variable assignment
    # for location, loc_vector in one_hot_encoding_map.items():
    #     index = get_one_hot_index(loc_vector)
    #     x = float(np.round(X[index], decimals=5))
    #     y = float(np.round(Y[index], decimals=5))
    #     print(f"{location} = {(x, y)}")
    
    target_loc_index = get_one_hot_index(one_hot_encoding_map[target_location])
    return (int(X[target_loc_index]), int(Y[target_loc_index]))

def main():
    
    example_instructions = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    example_target_location = "SHOVEL"
    expected_answer = (10185,13797)
    test(expected_answer, solution, example_instructions, example_target_location)

    instructions = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    target_location = "X"
    solve(solution, instructions, target_location)

if __name__ == "__main__":
    main()