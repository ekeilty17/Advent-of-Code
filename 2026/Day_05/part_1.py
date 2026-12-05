from pathlib import Path
from typing import Set, Callable
import re

from Day_05.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_05.load_input import load_input
from utils.solve import test, solve

def press_button(button: str, value: int) -> int:
    if button == "[bksp]":
        return value // 10
    
    if button == "[oct]":
        return int(format(value, 'o'))
    
    if m := re.search(r"\[(\d+)\]", button):
        x = int(m.group(1))
        return 10 * value + x
    
    if m := re.search(r"\[\*(\d+)\]", button):
        x = int(m.group(1))
        return value * x

    if m := re.search(r"\[/(\d+)\]", button):
        x = int(m.group(1))
        return value // x

    if m := re.search(r"\[(\d+)->(\d+)\]", button):
        x, y = m.group(1), m.group(2)
        return int(str(value).replace(x, y))

    raise ValueError(f"Uknown button type: {button}")

def press_all_buttons(buttons: Set[str], values: Set[int], press_button_func: Callable[[str, int], int]) -> Set[int]:
    updated_values = set()
    for button in buttons:
        for value in values:
            updated_values.add( press_button_func(button, value) )
    return updated_values

def bfs_plus_pruning(buttons: Set[str], initial_display_value: int, max_button_presses: int) -> Set[int]:

    reachable_values = set([initial_display_value])
    new_values = set([initial_display_value])
    for _ in range(max_button_presses):
        updated_values = press_all_buttons(buttons, new_values, press_button)
        new_values = updated_values.difference(reachable_values)
        reachable_values.update(updated_values)
    
    return sum(reachable_values)

def solution(buttons: Set[str], initial_display_value: int, max_button_presses: int) -> int:
    return bfs_plus_pruning(buttons, initial_display_value, max_button_presses)

def main():
    initial_display_value = 0
    max_button_presses = 3

    example_buttons = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 4268
    test(expected_answer, solution, example_buttons, initial_display_value, max_button_presses)

    buttons = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, buttons, initial_display_value, max_button_presses)

if __name__ == "__main__":
    main()