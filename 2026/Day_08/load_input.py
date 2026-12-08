from pathlib import Path
from typing import Tuple
import re

def load_input(input_path: Path) -> Tuple[str, int, int]:
    input_text = input_path.read_text()
    return parse_parameters(input_text)

def parse_parameters(input_text: str) -> Tuple[str, int, int]:
    m = re.search(r"Seed: ([a-z]+)\nPassword start: (\d+)\nPassword length: (\d+)", input_text)
    return m.group(1), int(m.group(2)), int(m.group(3))