from pathlib import Path
from typing import Set

def load_input(input_path: Path) -> Set[str]:
    buttons = input_path.read_text().strip().split(" ")
    return set(buttons)