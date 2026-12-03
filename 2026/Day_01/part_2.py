from pathlib import Path
from typing import List
import heapq
import math

from Day_01.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_01.load_input import load_input
from Day_01.part_1 import get_frequency, build_heap_elements
from utils.solve import test, solve

def solution(container_ids: List[int], n: int) -> int:
    freqs = get_frequency(container_ids)
    h = build_heap_elements(freqs)
    
    n_most_frequent = heapq.nsmallest(n, h)
    n_most_frequent_container_ids = tuple([container_id for _, container_id in n_most_frequent])
    return math.prod(n_most_frequent_container_ids)

def main():
    n = 3

    example_container_ids = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 193050
    test(expected_answer, solution, example_container_ids, n)

    container_ids = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, container_ids, n)

if __name__ == "__main__":
    main()