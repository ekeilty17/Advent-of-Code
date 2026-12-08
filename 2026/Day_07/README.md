# Day 8: Word Pass

[Problem Link](https://adventofcode.com/2026/day/8)

Both parts could utilize the same solution. Part 2 is by far the better solution

## Part 1

There are three types of instructions which I call `at`, `from` and `between`. The `at` instructions are all just assignments, so these are trivial to handle. The `from` instruction has 1 degree of freedom and the `between` instruction has 2 degrees of freedom. For example, with the instruction

```
B is +17,-161 from A
    --> B = A + (17, -161)
    --> A = B - (17, -161)
```

i.e. I can either solve for `A` given `B` or solve for `B` given `A`. Another example,

```
C is between A and B
    --> C = (A + B)/2
    --> A = 2*C - B
    --> B = 2*C - A
```

i.e., given the value of any two variables, I can solve for the third.

So in part 1, I encoded all instructions as well as their inverse instructions. Now, I have a giant list of instructions. I loop over them attempting to resolve any instructions which can be resolved. I stop once either all instructions are resolved or if no new instructions were resolved.

In part 1, this was enough to find the value of `SHOVEL`. However, it was not enough to find the value of `X` and solve part 2. But it is faster than part 2. 

## Part 2 

The reason part 1 does not work for part 2 (and does not work in general) is because solving for `X` requires inferencing. For example,

```
X is between GWSP and NGNWH
NBG is between GWSP and NGNWH
```

Therefore, we can infer that `X = NBG`. But this was not something the part 1 code could have resolved.

My solution for part 2 was to convert this into a giant system of linear equations. For example

```
A is at 10606,13707
B is +17,-161 from A
C is between A and B
```

gets converted to the following equations

```
 A          = (10606, 13707)
-A + B      = (17, -161)
 A + B - 2C = (0, 0)
```

which can be written as the following matrix

```
[[ 1  0  0]      [[A]       [[(10606, 13707)]
 [-1  1  0]   @   [B]    =   [(   17,  -161)]
 [ 1  1 -2]]      [C]]       [(    0,     0)]]
```

In general this system is fully determined since the number of instructions might be larger or smaller than the number of variables. So we are forced to use something like least squares or SVD to solve this system.

### Other Possible Approaches

An even better method (and probably faster) would be to use symbolic manipulation and theorem problem (something like [Z3](https://ericpony.github.io/z3py-tutorial/guide-examples.htm) in python, or coding it yourself). This would give you an exact solution.

I personally just did not feel like doing this.