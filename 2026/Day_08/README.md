# Day 8: Word Pass

[Problem Link](https://adventofcode.com/2026/day/8)

## Part 1

In part 1, I naively computed the full string. Not much to discuss.

## Part 2 

In part 2, the input is far too large for the brute force approach to work. The trick is to realize that given the index of a password character, you can compute the index of the character which generated it in the previous iteration. Then you can recurse until you reach the character from the input `seed`.

### Step 1: The Number of Iterations

**Goal**: Given an index `k` compute the number of iterations required to produce the `k`th character.

Let's look at the example password but partitioned by the iteration at which each character was generated.

```
|abcde|a|cb|edc|caed|ebcae|cdebca|accdebc|deaccdeb|bedeaccde|acbedeaccd|ceacbedeacc|
   ^   ^  ^  ^   ^     ^     ^       ^       ^         ^         ^           ^
 seed  1  2  3   4     5     6       7       8         9         10          11
```

In this view, we can see that at iteration `n`, the length of the string is

```python
len(seed) + triangular_number(n)
```

Now, given any character index `k`, we can express `k` in terms of the iteration it was generated at plus some offset

```python
k = len(seed) + triangular_number(n) + offset
```

For example,

```
                      k = 18
                        v
|abcde|a|cb|edc|caed|ebcae|
                    ^   ^
                n = 5   offset = 3
             triangular_number(5) = 15
```

We can compute `n` and `offset` like this

```python
n = math.ceil( inverse_triangular_number(k - len(seed)) )
offset = (k - len(seed)) - n
```

### Step 2: The Previous Iteration Index

**Goal**: Given an index `k`, compute the index of the character used to generate the `kth` character.

Let's again look at an example.

```
Step 5:
abcdeacbedccaed
    ^^^^^      vvvvv
abcdeacbedccaedebcae
```

If we isolate one of the characters

```
                     k
                     v
abcd|eacbe|dccaed|ebcae|
      ^
      k'
```

The character `b` at index `18` was generated using the character `b` at index `5`. 

From the procedure, we know we are taking the characters between `[n-1, 2n-2]` and reversing them, so the offset also gets reversed. Therefore, the formula is

```
k' = 2n-2 - offset
```

Note, in my actual implementation the indexes are a little bit different than what I've presented here, but it's equivalent.

### Step 3: Recurse

Now we have identified a smaller index which shares exactly the same character value. We can recurse on this process until we reach an index within the given `seed`.

### Asymptotic Analysis

#### Part 1

Since we compute the entire password, it will be

```
O(password_start + password_length)
```

#### Part 2

`k' = O(inverse_triangular_number(k)) = O(sqrt(k))`, and we effectively stop once `k' = 1`. Thus, this will take `log log k` iterations.

```
O(password_length * log log(password_start))
```

Since `password_start` is huge and `password_length` is small in part 2, this is a very effective algorithm.