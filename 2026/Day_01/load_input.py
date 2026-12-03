from pathlib import Path
from typing import List

def load_input(input_path: Path) -> List[int]:
    container_ids = input_path.read_text().splitlines()
    container_ids = [int(container_id) for container_id in container_ids]
    return container_ids