from pathlib import Path

from Day_08.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_08.load_input import load_input
from utils.solve import test, solve

def extend(string: str, i: int) -> str:
    a = None if i == 0 else i-1
    b = 2*i
    return string + string[b:a:-1]

def solution(seed: str, password_start: int, password_length: int) -> int:

    string = seed
    i = 0
    while len(string) < password_start-1 + password_length:
        string = extend(string, i)
        i += 1

    password = string[password_start-1: password_start-1+password_length]
    return password

def main():
    example_seed, example_password_start, example_password_length = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = "dceacbed"
    test(expected_answer, solution, example_seed, example_password_start, example_password_length)

    seed, password_start, password_length = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, seed, password_start, password_length)

if __name__ == "__main__":
    main()