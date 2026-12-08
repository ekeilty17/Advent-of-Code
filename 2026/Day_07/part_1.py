from pathlib import Path
from typing import List, Tuple, Dict, TypeAlias

from Day_07.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_07.load_input import load_input, Instruction
from utils.solve import test, solve

Coordinate: TypeAlias = Tuple[int, int]

def get_augmented_instructions(instructions: List[Instruction]) -> List[Instruction]:
    augmented_instructions = []
    
    for instruction in instructions:
        location = instruction["location"]
        augmented_instructions.append(instruction)
        
        if instruction["type"] == "from":
            ref_location = instruction["reference_location"]
            augmented_instructions.append({
                "location": ref_location,
                "type": "anti-from",
                "displacement": instruction["displacement"],
                "reference_location": location
            })
            
        elif instruction["type"] == "between":
            ref_location_1, ref_location_2 = instruction["reference_locations"]
            augmented_instructions.append({
                "location": ref_location_1,
                "type": "inverse-between",
                "reference_locations": (location, ref_location_2)
            })
            augmented_instructions.append({
                "location": ref_location_2,
                "type": "inverse-between",
                "reference_locations": (location, ref_location_1)
            })

    for i in range(len(instructions)):
        instr1 = instructions[i]
        if instr1["type"] != "between":
            continue
        loc_1 = instr1["location"]
        ref_loc_11, ref_loc_12 = instr1["reference_locations"]

        for j in range(i+1, len(instructions)):
            instr2 = instructions[j]
            if instr2["type"] != "between":
                continue
            loc_2 = instr2["location"]
            ref_loc_21, ref_loc_22 = instr2["reference_locations"]

            if loc_1 != loc_2 and ref_loc_11 == ref_loc_12 and ref_loc_21 == ref_loc_22:
                augmented_instructions.append({
                    "location": loc_1,
                    "type": "from",
                    "displacement": (0, 0),
                    "reference_location": loc_2
                })
                augmented_instructions.append({
                    "location": loc_2,
                    "type": "from",
                    "displacement": (0, 0),
                    "reference_location": loc_1
                })
            if loc_1 == loc_2 and ref_loc_11 != ref_loc_12 and ref_loc_21 == ref_loc_22:
                augmented_instructions.append({
                    "location": ref_loc_11,
                    "type": "from",
                    "displacement": (0, 0),
                    "reference_location": ref_loc_12
                })
                augmented_instructions.append({
                    "location": ref_loc_12,
                    "type": "from",
                    "displacement": (0, 0),
                    "reference_location": ref_loc_11
                })
            if loc_1 == loc_2 and ref_loc_11 == ref_loc_12 and ref_loc_21 != ref_loc_22:
                augmented_instructions.append({
                    "location": ref_loc_21,
                    "type": "from",
                    "displacement": (0, 0),
                    "reference_location": ref_loc_22
                })
                augmented_instructions.append({
                    "location": ref_loc_22,
                    "type": "from",
                    "displacement": (0, 0),
                    "reference_location": ref_loc_21
                })

    
    return augmented_instructions

def compute_instruction(coordinate_by_location: Dict[str, Coordinate], instruction: Instruction) -> bool:
    if not instruction:
        return False

    location = instruction["location"]
    if location in coordinate_by_location:
        return True
    
    if instruction["type"] == "at":
        coordinate_by_location[location] = instruction["coordinate"]
        return True

    if instruction["type"] == "from":
        ref_location = instruction["reference_location"]
        if ref_location not in coordinate_by_location:
            return False
        dx, dy = instruction["displacement"]
        x0, y0 = coordinate_by_location[ref_location]
        coordinate_by_location[location] = (x0 + dx, y0 + dy)
        return True

    if instruction["type"] == "anti-from":
            ref_location = instruction["reference_location"]
            if ref_location not in coordinate_by_location:
                return False
            dx, dy = instruction["displacement"]
            x0, y0 = coordinate_by_location[ref_location]
            coordinate_by_location[location] = (x0 - dx, y0 - dy)
            return True

    if instruction["type"] == "between":
        ref_location_1, ref_location_2 = instruction["reference_locations"]
        if not (ref_location_1 in coordinate_by_location and ref_location_2 in coordinate_by_location):
            return False
        x1, y1 = coordinate_by_location[ref_location_1]
        x2, y2 = coordinate_by_location[ref_location_2]
        coordinate_by_location[location] = ((x1 + x2)/2, (y1 + y2)/2)       # some of the middle points have fractional coordinates
        return True

    if instruction["type"] == "inverse-between":
            ref_location_1, ref_location_2 = instruction["reference_locations"]
            if not (ref_location_1 in coordinate_by_location and ref_location_2 in coordinate_by_location):
                    return False
            x1, y1 = coordinate_by_location[ref_location_1]
            x2, y2 = coordinate_by_location[ref_location_2]
            coordinate_by_location[location] = (2*x1 - x2, 2*y1 - y2)
            return True

    raise TypeError(f"Unknown instruction type '{instruction['type']}'")

def solution(instructions: List[Instruction], target_location: str) -> int:
    augmented_instructions = get_augmented_instructions(instructions)
    
    coordinate_by_location = {}
    unresolved_instructions = augmented_instructions
    while target_location not in coordinate_by_location:
        new_unresolved_instructions = []
        for instruction in unresolved_instructions:
            resolved = compute_instruction(coordinate_by_location, instruction)
            if not resolved:
                new_unresolved_instructions.append(instruction)
        
        if len(unresolved_instructions) == len(new_unresolved_instructions):
            raise Exception(f"Unable to resolve the coordinates of location '{target_location}'")
        unresolved_instructions = new_unresolved_instructions

    x, y = coordinate_by_location[target_location]
    return int(x), int(y)


def main():
    target_location = "SHOVEL"

    example_instructions = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = (10185,13797)
    test(expected_answer, solution, example_instructions, target_location)
    
    instructions = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, instructions, target_location)

if __name__ == "__main__":
    main()