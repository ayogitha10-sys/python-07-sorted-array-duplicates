def solve(numbers):
    unique = []
    for value in numbers:
        if not unique or unique[-1] != value:
            unique.append(value)
    numbers[:] = unique
    return len(numbers)
if __name__ == "__main__":
    print(solve([1, 1, 3, 3, 5]))
