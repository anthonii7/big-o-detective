import random
import time

# Part 1 - Classify These Functions

# Function A: O(1)
# it grabs the first item directly, so it takes the same time no matter how big data is

# Function B: O(n)
# it loops through every item once

# Function C: O(n^2)
# there's a loop inside a loop, so for each item it goes through the whole list again

# Function D: O(log n)
# n gets cut in half every time through the loop, so it only takes a few steps even for big n

# Function E: O(n log n)
# sum is O(n), sorted is O(n log n), and data[0] is O(1), so sorted is the slowest part and that's what counts


# Part 2 - Write and Benchmark

# O(n^2) - checks every pair with nested loops
def count_pairs_slow(numbers, target):
    count = 0
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                count += 1
    return count


# O(n) - one loop, uses a dictionary to remember how many times each number was seen
def count_pairs_fast(numbers, target):
    count = 0
    seen = {}
    for num in numbers:
        needed = target - num
        if needed in seen:
            count += seen[needed]
        seen[num] = seen.get(num, 0) + 1
    return count


target = 100

for size in [1000, 5000, 10000]:
    numbers = []
    for i in range(size):
        numbers.append(random.randint(1, 100))

    start = time.time()
    slow_result = count_pairs_slow(numbers, target)
    slow_time = time.time() - start

    start = time.time()
    fast_result = count_pairs_fast(numbers, target)
    fast_time = time.time() - start

    print(f"\nSize: {size}")
    print(f"  O(n^2): {slow_result} pairs in {slow_time:.4f} seconds")
    print(f"  O(n):   {fast_result} pairs in {fast_time:.4f} seconds")


# Benchmark output:
# Size: 1000
#   O(n^2): 4908 pairs in 0.0112 seconds
#   O(n):   4908 pairs in 0.0001 seconds
# Size: 5000
#   O(n^2): 123948 pairs in 0.2851 seconds
#   O(n):   123948 pairs in 0.0003 seconds
# Size: 10000
#   O(n^2): 494470 pairs in 1.1632 seconds
#   O(n):   494470 pairs in 0.0006 seconds
#
# when the list got 10x bigger the O(n^2) one got about 100x slower,
# but the O(n) one only got about 10x slower
