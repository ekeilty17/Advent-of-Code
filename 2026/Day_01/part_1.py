from pathlib import Path
from typing import List, Tuple, Dict
import heapq
import math

from Day_01.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_01.load_input import load_input
from utils.solve import test, solve

def python_library_solution(container_ids: List[int], n: int) -> int:
    from collections import Counter
    freqs = Counter(container_ids)
    n_most_frequent = freqs.most_common(n)
    n_most_frequent_container_ids = [container_id for container_id, _ in n_most_frequent]
    return math.prod(n_most_frequent_container_ids)

def get_frequency(container_ids: List[int])-> Dict[int, int]:
    freqs = {}
    for container_id in container_ids:
        if container_id not in freqs:
            freqs[container_id] = 1
        else:
            freqs[container_id] += 1
    return freqs

def build_heap_elements(freqs: Dict[int, int]) -> List[Tuple[int, int]]:
    h = [(count, container_id) for container_id, count in freqs.items()]
    # heapq.heapify(h)      # we actually don't need to heapify, the nsmallest and nlargest functions will do that for us
    return h
    
def solution(container_ids: List[int], n: int) -> int:
    freqs = get_frequency(container_ids)
    h = build_heap_elements(freqs)
    
    n_most_frequent = heapq.nlargest(n, h)
    n_most_frequent_container_ids = tuple([container_id for _, container_id in n_most_frequent])
    return math.prod(n_most_frequent_container_ids)

def main():
    n = 3

    example_container_ids = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 186276
    test(expected_answer, solution, example_container_ids, n)

    container_ids = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, container_ids, n)

if __name__ == "__main__":
    main()