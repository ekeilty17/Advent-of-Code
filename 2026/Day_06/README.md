# Day 6: Obscured Airfield

[Problem Link](https://adventofcode.com/2026/day/6)

## Background

The puzzle input is an [undirected graph](https://en.wikipedia.org/wiki/Graph_(discrete_mathematics)). I construct the [adjacency list](https://www.geeksforgeeks.org/dsa/adjacency-list-meaning-definition-in-dsa/) from the puzzle input. For an undirected graph, the **degree** of a vertex is defined as the number of edges coming into/out of that vertex. In both parts I utilize [Breadth-First Search](https://en.wikipedia.org/wiki/Breadth-first_search) (BFS). The important property here is that the depth of the BFS can be interpreted as the light's [Manhattan distance](https://en.wikipedia.org/wiki/Taxicab_geometry) from the starting light. I will use the notation `dist(u, v)` to indicate the BFS depth / Manhattan distance between vertex `u` and `v`. Note that because the graph is undirected `dist(u, v) = dist(v, u)`.

## Part 1

I had two solutions. The first was my initial try and the second is an optimization after some more thought. A key property is the fact that we can very easily distinguish between three types of lights in the square grid based on their degree
- `degree == 2` implies the light is a **corner**
- `degree == 3` implies the light is an **edge**
- `degree == 4` implies the light is on the **interior**

### Minimum Average Distance to an Edge

The first solution I use symmetry to argue that the center cell must be the cell with the minimum average distance to all lights on the **edge of the square**. So I compute the distance between all edge lights and all other lights. Then for each light I find the average distance to the edge cells and take the minimum.

### Maximum Distance to the Corners

Here, we add a **pseudo-source** connected to each corner and run BFS. The cell which is explored last will be the center cell.

## Part 2 

Part 2 is much more complicated. The key is you have to first figure out the coordinates of the corner lights, and this will let you calculate the coordinates of any other light.

### Computing the Coordinates of the Corners

I was really trying to get some type of matrix equation for this, but it was more complicated than I was hoping. The absolute values everywhere (from the Manhattan distance) means that it's non-linear. You can convert it into an integer programming problem, but that's kind of cheating.

Instead I solved it essentially by "guessing and checking" different orientations of the corners. I iterated over all permutations of 3 corners (`a`, `b`, `c`) and assumed they were oriented according to the diagram below.

```
- ..... (a)
|        .
u2       .
|        .
- ............. (x)
|        .       .
u1       .       .
|        .       .
- ..... (b) .............. (c)
         .       .          .
         .       .          .
         |--v1---|----v2----|
```

Given the actual coordinates of `x` are `(x1, x2)`, we can compute the coordinate of `a`, `b`, and `c` using the vertical and horizontal displacements `u1`, `u2`, `v1`, and `v2`.
- `(a) = (x1-v1, x2+u2)`
- `(b) = (x1-v2, x2-u1)`
- `(c) = (x1+v2, x2-u1)`

Using BFS we can compute the Manhattan distance between any two points. So, we can solve for `u1`, `u2`, `v1`, and `v2` via these two systems of equations.

$$
\begin{cases}
u_1 + u_2 = \texttt{dist(a, b)} \\
u_1 - u_2 = \texttt{dist(b, x)} - \texttt{dist(a, x)}
\end{cases}
\qquad
\begin{cases}
v_1 + v_2 = \texttt{dist(c, b)} \\
v_1 - v_2 = \texttt{dist(b, x)} - \texttt{dist(c, x)}
\end{cases}
$$

Now, we compute this for all of the unknown points and compare what values we get for the coordinates of `a`, `b`, and `c`. If the computed coordinates don't match, then that is not the correct configuration of corners. 

I believe there are pathological examples where two corner configurations could both give consistent assignments. However, this problem was not such a case. There was only 1 configuration of the corners which were consistent with the given coordinates.

### Computing the Target Coordinate

Now that we have the coordinates of the corners, it is relatively easy to compute the target coordinate. We can use triangulation.

We know the distance from the corner to the target light. Therefore, we can draw the "circle" of possible coordinates.

```
................
.......x........
......x.x.......
.....x...x......
....x..o..x.....
.....x...x......
......x.x.......
.......x........
................
```

Doing this for the three corners will give a unique intersection, which is the coordinate of the target light.

Note that this does not give a unique coordinate if you apply the same trick to the three given coordinates. I'll show a mini example of can happen.

```
..........................................
.....................1....................
....................1.1...................
...................1...1..................
..................1.....1.................
.................1.......1................
................1.........1...............
...............1...........1..............
..............1.............1.............
.............1...............1............
............1.................1...........
...........1...................1..........
............1.................1...........
.............1...2...........1............
..............1.2.2.........1.............
...............x...2.......1..............
..............2.1...2.....1...............
.............2...1...2...x................
............2.....1...2.x.3...............
...........2.......1...X...3..............
............2.......1.X.....3.............
.............2.......X.......3............
..............2.....x.........3...........
...............2...2.3.......3............
................2.2...3.....3.............
.................2.....3...3..............
........................3.3...............
.........................3................
..........................................
```

The `x` cells are where two of the "circles" overlap. The `X` are where all "circles" overlap. However, this can't happen for the corners because they lie at right angles with each other.

## Part 2 - Alternative Solution

A much easier solution to implement is to use a Monte Carlo approach. While the target light is ambiguous to triangulate, not all lights on the grid are. So we can pick points at random and attempt to triangulate them. If we find a new coordinate, we add it to the list of known coordinates and then again try to triangulate the target coordinate.

Running this method a couple of times, it only takes 1 or 2 more coordinates until we can determine the target coordinate. While there are probably pathological examples, in practice this is a very efficient algorithm. This is implemented in `part_2_alt.py`.