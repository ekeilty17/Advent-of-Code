from pathlib import Path
from typing import Dict, Set, Tuple

def load_input(input_path: Path) -> Dict[int, Set[int]]:
    lines = input_path.read_text().splitlines()
    return dict([parse_connected_lights(line) for line in lines])

def parse_connected_lights(line: str) -> Tuple[int, Set[int]]:
    light, connected_lights_str = line.split("-")
    connected_lights = [int(connected_light) for connected_light in connected_lights_str.split(",")]
    return int(light), set(connected_lights)
