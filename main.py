import time
import random


def quickSort(array: list[int]) -> list[int]:
    if not array or len(array) < 1:
        return array
    left = []
    right = []
    pivot_index = int(len(array) / 2)
    pivot = array.pop(pivot_index)
    for i in array:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)
    return quickSort(left) + [pivot] + quickSort(right)


def find_missing_ranges(frames: list[int]) -> dict:
    if not frames:
        return {"gaps": [], "longest_gap": [], "missing_count": 0}
    missing_ranges = []
    longest_num = 0
    longest_range = None
    missing_count = 0
    frames = quickSort(frames)
    for index, frame in enumerate(frames):
        if index + 1 == len(frames) or frames[index + 1] == frame + 1:
            continue
        gap = frames[index + 1] - (frame + 1)
        missing_count += gap
        current_range = [frame + 1, frames[index + 1] - 1]
        missing_ranges.append(current_range)
        if gap > longest_num:
            longest_num = gap
            longest_range = current_range

    return {
        "gaps": missing_ranges,
        "longest_gap": longest_range if longest_range else [],
        "missing_count": missing_count,
    }


def benchmark():
    # Small test
    start = time.time()
    result = find_missing_ranges([1, 2, 3, 5, 6, 10, 11, 16])
    end = time.time()
    print("Result:", result)
    print(f"Time for small test: {end - start:.8f} seconds\n")

    # Medium test
    frames = list(range(1, 10000))
    for _ in range(100):
        frames.pop(random.randint(0, len(frames) - 1))
    start = time.time()
    result = find_missing_ranges(frames)
    end = time.time()
    print(f"Time for medium test (10,000 elements): {end - start:.8f} seconds\n")

    # Large test
    frames = list(range(1, 1000000))
    for _ in range(1000):
        frames.pop(random.randint(0, len(frames) - 1))
    start = time.time()
    result = find_missing_ranges(frames)
    end = time.time()
    print(f"Time for large test (100,000 elements): {end - start:.8f} seconds\n")


if __name__ == "__main__":
    benchmark()
