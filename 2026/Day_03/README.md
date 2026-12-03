# Day 3: Foggy Forest

[Problem Link](https://adventofcode.com/2026/day/3)

## Part 1

A square is uniquely defined by the top left corner and its side length. So I iterate over the grid until I find a `#`. Then I check all side lengths and count the squares.

I'm curious if there is some bit-masking approach which could make this check much faster. But I don't see a faster algorithm from a theoretical perspective.

## Part 2 

The trick here is to find a way to uniquely identify rotated squares. I tried two approaches, with the latter only a marginal improvement. However, I think it should be much faster on a very sparse grid.

In both implementations, I have some debugging code which you can uncomment to see how we scan through all of the rotated squares.

### Window Anchor

We can think of a square as rotating with a **window**, where a window is an unrotated square. Windows are uniquely defined by a top left corner and a side length (exactly like in part 1). For example, the `O` character plus a side length of `4` would define this window.

```
......
.Oxxx.
.xxxx.
.xxxx.
.xxxx.
......
```

Then with a bit of trial-and-error it's fairly simple to compute all rotated squares within that window
```
......    ......    ......
.1..2.    ..1...    ...1..
......    ....2.    .4....
......    .4....    ....2.
.4..3.    ...3..    ..3...
......    ......    ......
```

I suspect this is the solution one is meant to find.

### Vertex Anchor

The only downside with the above approach is that we are going to check every square in every window. So a dense grid and sparse grid will do exactly the same computation. 

This inspired a second approach where instead I fix a vertex and compute all rotated squares about that vertex. In order to avoid repeats, we will assume that vertex is 1) the uppermost vertex and 2) the leftmost vertex for tie breaks. For example, 

```
........    ........    ........
....1..2    ....1...    ....1...
........    ......2.    ..4.....
........    ...4....    .....2..
....4..3    .....3..    ...3....
........    ........    ........
```

Thus, as we loop through the grid, if vertex `1` is not `#` then we can skip it.

Computing the rotated squares with this method is much more complicated than the window anchor approach. Refer to `vertex_anchor()` in `part_2.py` for those details. You also need to be careful about how you filter. For example, the unrotated square might not fix in the grid, but the rotated square could.

Unfortunately, the runtime only decreased by a few ms. I guess the grid wasn't sparse enough. It's also possible that I'm missing an obvious pruning condition in my loops.

## Other Potential Solutions

After solving this question, it dawned on me that every two points uniquely identifies a rotated square; interpreting those points as its top left and bottom right vertices. So long as you normalize for duplicate pairs, I think this is a more elegant solution for part 2. 

I was also playing around with using sparse encodings for the map, but nothing proved to be a performance gain. I blame Python.