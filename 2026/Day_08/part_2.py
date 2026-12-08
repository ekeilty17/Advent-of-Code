from pathlib import Path
from typing import Tuple
import math

from Day_08.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_08.load_input import load_input
from Day_08.part_1 import extend
from utils.solve import test, solve

def triangular_number(n: int) -> int:
    """
    T = n*(n+1)/2
    """
    return n * (n+1) // 2

def inverse_triangular_number(T: int) -> int:
    """
    n = -0.5 + sqrt(2T + 0.25)
    """
    return math.ceil(-0.5 + math.sqrt(2*T + 0.25))

def get_kth_character(seed: str, k: int) -> str:
    """
    To be compatible with the triangular number formula, k is indexing at 1
    """

    while k > len(seed):
        num_generated_characters = k - len(seed)
        iteration_generated = inverse_triangular_number(num_generated_characters)
        iteration_index = triangular_number(iteration_generated) - num_generated_characters
        k = iteration_generated + iteration_index

    return seed[k-1]

def solution(seed: str, password_start: int, password_length: int, password_start_adjustment: int) -> int:
    password_start += password_start_adjustment

    password = ""
    for k in range(password_start-1, password_start-1+password_length):
        password += get_kth_character(seed, k+1)

    return password

def main():
    password_start_adjustment = 0 #100000000000000

    example_seed, example_password_start, example_password_length = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    example_password_start, example_password_length = 16, 8
    expected_answer = "edebcaac"
    test(expected_answer, solution, example_seed, example_password_start, example_password_length, password_start_adjustment)

    seed, password_start, password_length = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    # solve(solution, seed, password_start, password_length, password_start_adjustment)

if __name__ == "__main__":
    main()