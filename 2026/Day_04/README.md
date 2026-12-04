# Day 4: Perilous Pier

[Problem Link](https://adventofcode.com/2026/day/4)

## Part 1 and Part 2

I can't say I did anything super clever here. My algorithm is the following
1. Fix a length `k`
2. chunk the given barcode into contiguous chunks of length `k` (pad the last chunk with `?`s)
3. Compare the chunks for **compatibility** meaning no contradictory colors overlap
4. If not compatible, then increment `k` and loop back to 2
5. If all chunks are compatible then `k` is the minimum number of instructions

This algorithm will always produce an answer because when `k` is equals the total length of the barcode it will by definition be compatible. 

I'm sure there are a thousand micro-optimizations that one could make to get this to run super fast. But I think almost all solutions will have to follow the above steps in some form.

The worst-case runtime will be if the minimum instruction is just the entire barcode. Each iteration of the algorithm iterates through every barcode element once to check for compatibility, i.e. `O(n)`. Thus, this algorithm is `O(n^2)` worst-case.