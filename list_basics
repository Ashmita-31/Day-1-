# ============================================================
# File: lists_basics.py
# Topic: Lists in Python (we use lists as arrays in DSA)
# ============================================================

nums = [10, 20, 30, 40, 50]

print(nums[0])      # first element
print(nums[-1])     # last element (negative indexing)
print(nums[1:4])    # slicing → elements from index 1 to 3

# Common list operations
nums.append(60)         # add element at the end
nums.insert(0, 5)       # insert 5 at index 0
nums.pop()              # remove last element
nums.remove(20)         # remove the value 20

print(len(nums))        # length of list
print(30 in nums)       # check if 30 exists in list

# Looping through list
for num in nums:
    print(num)

# -------------------- Practice Exercise --------------------
# Create a list of 5 numbers
# Print the sum of all numbers
# Print the largest number


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a beginner learning DSA with Python.
Explain the code in lists_basics.py in simple language.

Also cover:
1. Difference between append() and insert()
2. What is negative indexing?
3. How does the 'in' operator work?
4. Give 4 practice problems on lists that are useful for DSA.
5. Time complexity of common list operations (append, insert, remove, access).
"""


****************************************************************************************************************************************************************************************
******************************************************************************************************************************************************************************************
# Lists in Python – Answers

 1. Difference between append() and insert()

Both `append()` and `insert()` are used to add elements to a list.

### append()

- Adds an element at the end of the list.
- Takes only one argument (the value to add).

Example:

```python
nums = [10, 20, 30]

nums.append(40)

print(nums)
```

Output:
```text
[10, 20, 30, 40]
```

### insert()

- Adds an element at a specific position in the list.
- Takes two arguments: index and value.

Example:

```python
nums = [10, 20, 30]

nums.insert(1, 15)

print(nums)
```

Output:
```text
[10, 15, 20, 30]
```

### Difference

| Feature | append() | insert() |
|---|---|---|
| Purpose | Adds at the end | Adds at a specific position |
| Arguments | One | Two |
| Position | Last position | Specified index |
| Time complexity | O(1) amortized | O(n) |
****************************************************************************************************************************************************************************************************
 2. What is negative indexing?

Negative indexing means accessing list elements from the end of the list.

* -1 represents the last element.
* -2 represents the second-last element.
* -3 represents the third-last element.

Example:

```python
nums = [10, 20, 30, 40, 50]

print(nums[-1])
print(nums[-2])
print(nums[-3])
```

Output:

```text
50
40
30
```

**Real-life example:**

If you want to access the last item in a shopping list, you can use `list[-1]` instead of calculating its index.
**********************************************************************************************************************************************************************************************************
 3. How does the 'in' operator work?

The `in` operator checks whether a particular element exists in a list.

- If the element exists, it returns `True`.
- If the element does not exist, it returns `False`.

Example:

```python
nums = [10, 20, 30, 40, 50]

print(30 in nums)
print(60 in nums)
```

Output:

```text
True
False
```

### Another example:

```python
fruits = ["apple", "banana", "mango"]

if "banana" in fruits:
    print("Fruit found")
else:
    print("Fruit not found")
```

Output:

```text
Fruit found
```

**Time complexity:** O(n) in the average case for a list, because Python may need to check elements one by one.
**********************************************************************************************************************************************************************************
 4. Give 4 practice problems on lists that are useful for DSA.

### Problem 1: Find the Sum of All Elements

Create a list of numbers and calculate their total sum.

```python
nums = [10, 20, 30, 40, 50]

total = 0

for num in nums:
    total += num

print("Sum:", total)
```

Output:

```text
Sum: 150
```

### Problem 2: Find the Largest Number

Find the maximum number in a list without using the max() function.

```python
nums = [15, 45, 10, 80, 25]

largest = nums[0]

for num in nums:
    if num > largest:
        largest = num

print("Largest:", largest)
```

Output:

```text
Largest: 80
```

### Problem 3: Reverse a List

Reverse the elements of a list.

```python
nums = [10, 20, 30, 40, 50]

reversed_nums = nums[::-1]

print(reversed_nums)
```

Output:

```text
[50, 40, 30, 20, 10]
```

### Problem 4: Find Duplicate Elements

Find duplicate values in a list.

```python
nums = [10, 20, 30, 20, 40, 10]

seen = set()

for num in nums:
    if num in seen:
        print(num)
    else:
        seen.add(num)
```

Output:

```text
20
10
```

These four problems help develop basic DSA problem-solving skills.
************************************************************************************************************************************************************************************************
 5. Time complexity of common list operations

Time complexity describes how the number of operations grows when the list size increases.

| List Operation | Time Complexity | Explanation |
|---|---|---|
| append() | O(1) amortized | Adds an element at the end |
| insert() | O(n) | May shift existing elements |
| remove() | O(n) | Searches for the value and shifts elements |
| Access by index | O(1) | Directly accesses an element |

### Example 1: append()

```python
nums = [10, 20, 30]
nums.append(40)
```

Time Complexity: O(1) amortized.

### Example 2: insert()

```python
nums = [10, 20, 30]
nums.insert(0, 5)
```

Time Complexity: O(n), because existing elements may need to shift.

### Example 3: remove()

```python
nums = [10, 20, 30]
nums.remove(20)
```

Time Complexity: O(n), because Python searches for the value and shifts elements after removal.

### Example 4: Access by index

```python
nums = [10, 20, 30]
print(nums[1])
```

Time Complexity: O(1), because Python directly accesses the specified index.

**Conclusion:**

Python lists are important in Data Structures and Algorithms. Understanding list operations and their time complexities helps us write efficient programs and solve technical interview problems.
*********************************************************************************************************************************************************************************************************************
************************************************************************************************************************************************************************************************************************
