# Advent of Code

This is a repository containing my solutions to the annual [Advent of Code](https://adventofcode.com/about). I think these are great problems to exercise the algorithms and data structures skills.

I was a bit late to the party and only heard about this in 2025. So when I'm in the mood I go back and do some of the problems from past years.

## Repository Structure

This repository is organized such that each year is self-contained. In order to run any particular year, you should `cd` into that year, i.e.
```
cd 2025/
```
See the `README.md` instructions in each year's folder for more details.

## My Philosophy

The vibe I get from reddit and reading others' solutions is that their priorities are generally

1. Find any solution that terminates
2. Find the fastest possible solution
3. Find a solution in the least amount of code

By contrast, **my priorities are**
1. Find any solution that terminates
2. Find a solution that is asymptotically efficient and utilizes a well-known algorithm or approach
3. Write the solution such that it is easily understandable

The difference between the two priority 2's is subtle but important. When trying to find the _fastest possible solution_, you will overfit to the specifics of the problem. People will often keep grid inputs as 1D arrays rather than convert them into a 2D data structure in order to avoid copying the input. I've seen people develop [perfect hash functions](https://en.wikipedia.org/wiki/Perfect_hash_function) or utilizing "magic numbers" to remap ASCII values. If that's what you love, all the power to you. That's just not what I am personally interested in. In short, I am not solution-oriented; I am method-oriented.

I also take issue with priority 3. When you condense your code into the least amount of characters, it makes it utterly unreadable. Most of the time when I read the solutions of others, I have no clue what's going on. I actually want to do the opposite. I will happily write more lines of code if it means that it's more readable.

## My Rules

Some people refuse to use any libraries. While I understand the sentiment, I have a more nuanced opinion. I aim to **engage with the spirit of the problem**. Libraries which facilitate the implementation of known data structures are totally fine. Libraries which "solve the problem for me" are not. I will explain with an example.

Consider the problem in `2026/Day_01/part_1.py`. Essentially the question is to find the top 3 most frequent elements in a list. In the `collections` library in Python, there is the [`Counter`](https://docs.python.org/3/library/collections.html#collections.Counter) class, which essentially solves this problem for you. 

```python
from collections import Counter
freqs = Counter(container_ids)
n_most_frequent = freqs.most_common(n)
n_most_frequent_container_ids = [container_id for container_id, _ in n_most_frequent]
```

In my opinion, this is cheating. You haven't engaged with the spirit of the problem. The goal of this problem is to think about how to efficiently count elements in a list and find the maximum in a large list of integers. 

On the other hand, you'll notice that in my actual solution, I use the [`heapq`](https://docs.python.org/3/library/heapq.html) library in Python. So why don't I think using this library is cheating? Because the problem is not about heaps. I chose to use a heap as my underlying data structure in order to solve the problem of finding the top 3 maximum values. I, of course, could implement a heap on my own, but I've done this already in undergrad and I don't find it a particularly interesting use of my time. Heaps are a long established and well-known data structure. So I think I should be able to just use them.

On yet another hand, if a small part of the solution involves counting elements, I might use the [`Counter`](https://docs.python.org/3/library/collections.html#collections.Counter) library just to reduce my code. It all depends on if that was a fundamental task in arriving at the solution or just a preparation step before entering the core algorithm.

So what does this ultimately mean? I will allow myself to use something like [`numpy`](https://numpy.org/) when complex grid logic is required. If I need to compute a factorial, I'm just going to import [`math`](https://docs.python.org/3/library/math.html). But if a problem requires [DFS](https://en.wikipedia.org/wiki/Depth-first_search) or [A*](https://en.wikipedia.org/wiki/A*_search_algorithm), then I will write those algorithms myself rather than using `networkx`.