from pathlib import Path
from typing import List, Dict, Any, TypeAlias
import re

Instruction: TypeAlias = Dict[str, Any]

def load_input(input_path: Path) -> List[Instruction]:
    lines = input_path.read_text().splitlines()
    return [parse_instruction(instruction_str) for instruction_str in lines]

def parse_instruction(instruction_str: str) -> Instruction:
    if m := re.search(r"([A-Z]+) is at (\d+),(\d+)", instruction_str):
        return {
            "location": m.group(1), 
            "type": "at", 
            "coordinate": (int(m.group(2)), int(m.group(3)))
        }
    
    if m := re.search(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", instruction_str):
        return {
            "location": m.group(1),
            "type": "from",
            "displacement": (int(m.group(2)), int(m.group(3))),
            "reference_location": m.group(4)
        }
    
    if m := re.search(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", instruction_str):
        return {
            "location": m.group(1),
            "type": "between",
            "reference_locations": (m.group(2), m.group(3))
        }

    raise ValueError(f"failed to parse instruction: '{instruction_str}'")