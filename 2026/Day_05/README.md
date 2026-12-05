# Day 5: Rhythmic Factory

[Problem Link](https://adventofcode.com/2026/day/5)

## Background

The name of the game is efficiently searching the space of possible display values, which means reducing repeated computation as much as possible.

Starting with a display value of `0` each button will (possibly) produce a new value. We can think of the space of possible display values as a search tree with `k`th layer representing the all values reachable via `k` button presses.

For example, if we consider just two buttons `[1]` and `[*2]`
```
                0
            /       \
          1            0
       /    \        /   \
     11      2      1     0
    /  \    / \    / \   / \
  111  22 21   4  11  2 1   0
```

You'll notice that `0` repeats infinitely down the rightmost path. Consequently, the `1 - (11, 2)` subtree will keep repeating. But we've already processed the value `0`, so we can prune these branches of the search.

```
                0
            /       \
          1            0
       /    \
     11      2
    /  \    / \
  111  22 21   4
```

So all we need to do is remember which values we have already processed and prune branches which have already been explored.

## Part 1 and Part 2

Both parts are implemented as a [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search) with pruning of values which have already been explored. I do this by maintaining three sets
- `reachable_values`: all values created by the button presses
- `new_values`: unexplored values in the current iteration
- `updated_values`: result of applying all button presses to `new_values`

In each iteration, we apply the following update

```python
updated_values = press_all_buttons(buttons, new_values)
new_values = updated_values.difference(reachable_values)
reachable_values.update(updated_values)
```

Using the above as an example
```
Initialization:
    reachable_values = {}
    new_values = {0}

Iteration 1:
    updated_values = {1, 0}
    new_values = {1}            <-- 0 pruned from search
    reachable_values = {0, 1}

Iteration 2:
    updated_values = {11, 2}
    new_values = {11, 2}
    reachable_values = {0, 1, 2, 11}

Iteration 3:
    updated_values = {111, 22, 21, 4}
    new_values = {111, 22, 21, 4}
    reachable_values = {0, 1, 2, 4, 11, 21, 22, 11}
```

In part 1, we iterate 3 times and return the sum of `reachable_values`. In part 2, we iterate until `new_values == {}` and again return the sum of `reachable_values`.
