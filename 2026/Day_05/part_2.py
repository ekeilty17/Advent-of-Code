from pathlib import Path
from typing import Set

from Day_05.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_05.load_input import load_input
from Day_05.part_1 import press_button as press_button_part_1
from Day_05.part_1 import press_all_buttons
from utils.solve import test, solve

def press_button(button: str, value: int, max_display_length: int) -> int:
    new_value = press_button_part_1(button, value)
    return value if len(str(new_value)) > max_display_length else new_value

def bfs_plus_pruning(buttons: str, initial_display_value: int, max_display_length: int) -> Set[int]:

    reachable_values = set([initial_display_value])
    new_values =  set([initial_display_value])
    while new_values:
        updated_values = press_all_buttons(buttons, new_values, lambda b, v: press_button(b, v, max_display_length))
        new_values = updated_values.difference(reachable_values)
        reachable_values.update(updated_values)

    return sum(reachable_values)

def solution(buttons: str, initial_display_value: int, max_display_length: int) -> int:
    return bfs_plus_pruning(buttons, initial_display_value, max_display_length)

def main():
    initial_display_value = 0
    max_display_length = 4

    example_buttons = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 35332647
    test(expected_answer, solution, example_buttons, initial_display_value, max_display_length)

    buttons = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, buttons, initial_display_value, max_display_length)

if __name__ == "__main__":
    main()