# PYTHON LIST METHODS - QUICK REFERENCE

# 1. APPEND - Add single element
fruits = ["apple", "banana"]
fruits.append("orange")
print(f"append: {fruits}")

# 2. CLEAR - Remove all
numbers = [1, 2, 3]
numbers.clear()
print(f"clear: {numbers}")

# 3. COPY - Create copy
original = [1, 2, 3]
copied = original.copy()
print(f"copy: {copied}")

# 4. COUNT - Count occurrences
colors = ["red", "blue", "red", "green"]
print(f"count('red'): {colors.count('red')}")

# 5. EXTEND - Add multiple items
list1 = [1, 2]
list1.extend([3, 4])
print(f"extend: {list1}")

# 6. INDEX - Find position
animals = ["dog", "cat", "bird"]
print(f"index('cat'): {animals.index('cat')}")

# 7. INSERT - Insert at position
items = ["apple", "orange"]
items.insert(1, "banana")
print(f"insert: {items}")

# 8. POP - Remove and return
stack = [10, 20, 30]
popped = stack.pop()
print(f"pop: {stack}, returned: {popped}")

# 9. REMOVE - Remove first occurrence
data = [1, 2, 3, 2]
data.remove(2)
print(f"remove: {data}")

# 10. REVERSE - Reverse list
sequence = [1, 2, 3]
sequence.reverse()
print(f"reverse: {sequence}")

# 11. SORT - Sort list
nums = [3, 1, 4, 1, 5]
nums.sort()
print(f"sort: {nums}")

