# Day 2: Fulminating Farmland

[Problem Link](https://adventofcode.com/2026/day/2)

## Part 1

The crux of the problem is computing the distance between any two waypoints. For example

```
roygbvroygbv
^--^  = 3

roygbvroygbv
 ^----^  = 5

roygbvroygbv
   ^-----^  = 6
```

This is elegantly solved using [modular arithmetic](https://en.wikipedia.org/wiki/Modular_arithmetic). We can take the difference between the index of the current color and the target color modular the length of the repeating pattern

```python
distance = (target.index - current.index) % len(pattern)
```

This works with one exception. When the target color matches the current color, this will give `0` but in the problem we traverse to the next instance. So we just need a correction line.

```python
distance = len(pattern) if distance == 0 else distance
```

The last trick to make this run ultra fast is to appropriately preprocess the color indices. Rather than storing `pattern = "roygbv"` and doing `pattern.index('y')` we can store an inverse index

```python
pattern_index = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
```

and now the index lookup is `O(1)`.

## Part 2 

This can be solved with a greedy algorithm. Since we start at `r` and given the pattern `roygbv`, then the farther we can travel would be another `r`. After that it would be `v`, `b`, `g`, `y`, `o`. The full preference order would be.

```
rvbgyo
```

And the same argument applies for any other starting color. The preferred order is the reverse order of the given pattern but starting at the current color.

Therefore, the solution is to re-arrange the program according to this order. For example
```
rybryb --> rrbbyy
vrvbvg --> rvvvbg
groovyyoyo --> rvgyyyoooo
roygbvroygbvroygbv --> rrrvvvbbbgggyyyooo
```

Now we can compute the distance of this optimal program. If we want to be ultra-efficient we don't even have to explicitly compute the optimal program. We can just compute it based on color frequencies. See `part_2.py` for the coding details.