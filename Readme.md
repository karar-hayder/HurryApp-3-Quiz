# Hackathon Candidate Problem-Solving Quiz

## Problem Title: **Detecting Missing Video Frames**

---

## Background

You’re building a smart surveillance platform. The platform processes video feeds from smart cameras as a stream of image frames. Each frame has a unique, incremental number (1, 2, 3, …). However, due to network issues or hardware lag, some frames may not be received. Your task is to analyze the received frame numbers and detect which frames are missing.

---

## Problem Description

You are given an unordered list of frame numbers that the server received. Frame numbers start from 1, and the highest number in the list indicates the expected total number of frames.

Some frames are missing in the list. You need to write a function that:

1. Detects the missing frame ranges (gaps).
2. Identifies the longest missing range.
3. Counts the total number of missing frames.

---

## Function Signature

def find_missing_ranges(frames: list[int]) -> dict:
    pass

### Input

* frames: a list of integers ([1, 2, 3, 5, 6, 10, 11, 16])
* The list is unordered.
* Frame numbers are positive integers starting from 1.
* Some numbers may be missing.
* Do not use built-in sort functions, such as frames.sort().

### Output

Return a dictionary with the following keys:

* "gaps": a list of [start, end] pairs showing missing frame ranges.
* "longest_gap": the gap with the most missing frames.
* "missing_count": the total number of missing frames.

### Example

frames = [1, 2, 3, 5, 6, 10, 11, 16]
Expected Output:
{
    "gaps": [[4, 4], [7, 9], [12, 15]],
    "longest_gap": [12, 15],
    "missing_count": 8
}

### Rules & Constraints

* Do not use sort() or similar built-in sorting functions.
* Do not use third-party libraries like NumPy or Pandas.
* Try to make the solution as efficient as possible.
* Assume there are no duplicate frame numbers in the input list.

### Evaluation Criteria

* Correctness of the logic.
* Handling of edge cases.
* Efficiency and code clarity.
* Respecting the constraints (especially not using .sort())

## Code Explanation

The provided code implements a function to find missing ranges in a list of frame numbers, as well as benchmarking its performance on different input sizes.

### Main Components

#### 1. `quickSort(array: list[int]) -> list[int]`

* A custom implementation of the quicksort algorithm to sort the input list of frame numbers.

* This is necessary because the use of built-in sorting functions like `.sort()` is not allowed.
* The function recursively partitions the array around a pivot and sorts the left and right subarrays.

#### 2. `find_missing_ranges(frames: list[int]) -> dict`

* **Purpose:** Given a list of frame numbers (possibly with missing numbers), it identifies:
  * All missing ranges (as `[start, end]` pairs).
  * The longest missing range.
  * The total count of missing frames.

* **How it works:**
  * Sorts the input frames using `quickSort`.
  * Iterates through the sorted frames, checking for gaps between consecutive numbers.
  * For each gap, records the missing range and updates the count of missing frames.
  * Tracks the longest missing range.
  * Returns a dictionary with keys `"gaps"`, `"longest_gap"`, and `"missing_count"`.

#### 3. `benchmark()`

* **Purpose:** Tests the `find_missing_ranges` function on three datasets of increasing size to measure performance.

* **Benchmarks:**
  * **Small test:** Uses a small, hardcoded list to demonstrate correctness and output format.
  * **Medium test:** Generates a list of 10,000 consecutive frames, randomly removes 100 frames, and measures execution time.
  * **Large test:** Generates a list of 1,000,000 consecutive frames, randomly removes 1,000 frames, and measures execution time.
* **Output:** Prints the results and the time taken for each test.

### Example Output

Input

```python
frames = [1, 2, 3, 5, 6, 10, 11, 16]
```

Output

```json
{
    "gaps": [[4, 4], [7, 9], [12, 15]],
    "longest_gap": [12, 15],
    "missing_count": 8
}
```

#### Execution Time

```bash
Time for small test: 0.0000xxxx seconds
```

#### Medium Test (10,000 frames, 100 missing)

```bash
Time for medium test (10,000 elements): 0.0xxx seconds
```

#### Large Test (1,000,000 frames, 1,000 missing)

```bash
Time for large test (1,000,000 elements): x.xxx seconds
```

### My Results

```bash
Result: {'gaps': [[4, 4], [7, 9], [12, 15]], 'longest_gap': [12, 15], 'missing_count': 8}
Time for small test: 0.00000000 seconds

Time for medium test (10,000 elements): 0.00652504 seconds

Time for large test (100,000 elements): 0.93539643 seconds
```

### What do these results mean?

These benchmarks show that the function can analyze missing frames extremely efficiently. Small frame gaps (like a single missing frame) would correspond to brief, almost unnoticeable skips in video playback, while larger gaps represent potential recording outages or network failures that could compromise surveillance footage. Since the algorithm can process tens of thousands of frames in just milliseconds — and even one hundred thousand frames in under a second — it’s practical for real-world security systems that need to monitor multiple video streams in real time without delay.

## Edge Cases

The solution handles the following scenarios:

Empty input list

```python
frames = []
# Output: {"gaps": [], "longest_gap": [], "missing_count": 0}
```

No missing frames

```python
frames = [1, 2, 3, 4, 5]
# Output: {"gaps": [], "longest_gap": [], "missing_count": 0}
```

Single frame input

```python
frames = [1]
# Output: {"gaps": [], "longest_gap": [], "missing_count": 0}
```

All frames missing except first and last

```python
frames = [1, 10]
# Output: {"gaps": [[2, 9]], "longest_gap": [2, 9], "missing_count": 8}
```
