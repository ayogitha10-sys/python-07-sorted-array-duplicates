# 07 · Sorted array duplicates

Keep one copy of each number in a sorted list, updating the original list. Return its new length.

**Try first** — What will `solve([1, 1, 3, 3, 5])` return? Write your guess before opening the solution.

<details>
<summary>Solution and line-by-line walkthrough</summary>

```python
def solve(numbers):
    unique = []
    for value in numbers:
        if not unique or unique[-1] != value:
            unique.append(value)
    numbers[:] = unique
    return len(numbers)
if __name__ == "__main__":
    print(solve([1, 1, 3, 3, 5]))
```

**Returned value** — `3`

1. `def solve(numbers):` — Define a function called solve. Its inputs are numbers.
2. `unique = []` — Collect one copy of each value.
3. `for value in numbers:` — Read the sorted input from left to right.
4. `if not unique or unique[-1] != value:` — Accept the first value safely or a change from the previous one.
5. `unique.append(value)` — Save this new distinct value.
6. `numbers[:] = unique` — Replace the contents so the caller sees the change.
7. `return len(numbers)` — Count the remaining entries.
8. `if __name__ == "__main__":` — Run the example only when this file is launched directly.
9. `print(solve([1, 1, 3, 3, 5]))` — Call solve with the example values and display what it returns.

</details>

## Practice

1. Predict `solve([])`.
2. Why is comparing only neighbors enough?

<details>
<summary>Check your answers</summary>

1. `0`
2. Sorting makes equal values sit together.

</details>

## Run it

With Python 3.10 or newer, run `python solution.py` in this folder. Change the last line to try your own input. Run `python test_solution.py` to check both examples.

[Original practice link](https://www.geeksforgeeks.org/problems/remove-duplicate-elements-from-sorted-array/1)

This is a standalone learning exercise. Online judges may use a different function signature or input format.
