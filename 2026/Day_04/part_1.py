from pathlib import Path
from typing import List

from Day_04.const import DAY, INPUT_FILE_NAME
from Day_04.const import EXAMPLE_INPUT_FILE_NAME_PART_1 as EXAMPLE_INPUT_FILE_NAME
from Day_04.load_input import load_input
from utils.solve import test, solve

def chunk_and_pad_string(s: str, k: int) -> List[str]:
    return [s[i:i+k].ljust(k, '?') for i in range(0, len(s), k)]

def is_characters_compatible(*characters: str) -> bool:
    """
    `?` is a wildcard character
    returns True if all non `?` characters are equal
    """
    non_question_mark = [x for x in characters if x != "?"]
    if not non_question_mark:
        return True
    return all(x == non_question_mark[0] for x in non_question_mark)

def get_instruction_by_length(barcode: str, length: int) -> str:
    """
    This function assumes the chunks are compatible
    An `x` in the returned instruction means that `x` could be replaced with any singular color
    """
    instruction = list("?" * length)
    for i in range(0, len(barcode), length):
        chunk = barcode[i:i+length]
        for j in range(len(chunk)):
            if instruction[j] == "?":
                instruction[j] = chunk[j]
    return "".join(instruction).replace("?", "x")

def compute_minimum_number_of_instructions(barcode: str) -> int:

    for length in range(1, len(barcode)):
        chunks = chunk_and_pad_string(barcode, length)
        
        if all(is_characters_compatible(*characters) for characters in zip(*chunks)):
            # Not necessary for the solution, but if you wanted to see the minimized instruction
            # minimum_instruction = get_instruction_by_length(barcode, length)
            # print(f"{barcode} --> {minimum_instruction}")
            return length

    return len(barcode)

def solution(barcodes: List[str]) -> int:
    total_instructions = 0
    for barcode in barcodes:
        minimum_number_of_instructions = compute_minimum_number_of_instructions(barcode)
        total_instructions += minimum_number_of_instructions

    return total_instructions

def main():
    example_barcodes = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 16
    test(expected_answer, solution, example_barcodes)

    barcodes = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, barcodes)

if __name__ == "__main__":
    main()