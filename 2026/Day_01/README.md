# Day 1: Dusty Shed

[Problem Link](https://adventofcode.com/2026/day/1)

## Part 1

Very cute problem to start off. The built-in library [Counter](https://docs.python.org/3/library/collections.html#collections.Counter) essentially solves this problem for us (see `python_library_solution()` in `part_1.py`), but that somewhat takes the fun out of the problem. So let's explore a more manual solution.

The first step is to create a frequency count of each container ID. For the example input this would be

```python
{57: 6, 43: 5, 76: 4, 78: 3, 45: 2,  55: 1}
```

This can be computed in `O(n)` time by iterating linearly through the list and using dictionaries.

From here of course you could just do a linear search for the top 3 elements with the largest counts. But a more elegant solution is to use the [Heap](https://en.wikipedia.org/wiki/Heap_(data_structure)) data structure.

First, convert the elements into a list of the form `(<count>, <container_id>)`. For the example input this would be

```python
[(6, 57), (5, 43), (4, 76), (3, 78), (2, 45), (1, 55)]
```

This way, the count is what is read first when comparing tuples. Now we can build a max-heap and pop the top `k` elements off.

Building the heap is `O(n)` and popping from the heap is `O(log n)`.

## Part 2 

The exact same as part 1 except we build a min-heap instead of a max-heap.