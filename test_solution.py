from solution import solve

assert solve([1, 1, 3, 3, 5]) == 3
assert solve([]) == 0
items = [1, 1, 3, 3, 5]
solve(items)
assert items == [1, 3, 5]
print("Checks passed")
