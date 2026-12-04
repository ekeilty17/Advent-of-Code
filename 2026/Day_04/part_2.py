from pathlib import Path
from typing import List

from Day_04.const import DAY, INPUT_FILE_NAME
from Day_04.const import EXAMPLE_INPUT_FILE_NAME_PART_2 as EXAMPLE_INPUT_FILE_NAME
from Day_04.load_input import load_input
from Day_04.part_1 import solution as part_1_solution
from utils.solve import test, solve

def solution(barcodes: List[str]) -> int:
    barcode = "".join(barcodes)
    return part_1_solution([barcode])

def main():
    example_barcodes = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 16
    test(expected_answer, solution, example_barcodes)

    barcodes = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, barcodes)

if __name__ == "__main__":
    main()