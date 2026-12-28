# ============================================================
# File: dictionaries_sets.py
# Topic: Dictionaries and Sets (very useful in DSA)
# ============================================================

# Dictionary stores key-value pairs
student = {
    "name": "Sairam",
    "age": 25,
    "marks": 88
}

print(student["name"])
print(student.get("age"))

student["city"] = "Chennai"     # adding new key
print(student)

# Set stores unique values only
nums = {1, 2, 2, 3, 4, 4}
print(nums)                     # {1, 2, 3, 4}

nums.add(5)
print(3 in nums)                # True

# -------------------- Practice Exercise --------------------
# Create a dictionary of 3 students and their marks
# Print the student with highest marks


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a beginner in DSA using Python.
Explain dictionaries and sets from the code in dictionaries_sets.py.

Also explain:
1. When should I use a dictionary in DSA problems?
2. When should I use a set?
3. Time complexity of lookup in dict and set
4. Give 4 common DSA problems that use dictionary or set
5. Difference between list and set
"""

********************************************************************************************************************************************************************************************************************
********************************************************************************************************************************************************************************************************************

# Dictionaries and Sets – Answers
  
 1. When should I use a dictionary in DSA problems?
A dictionary is used when we want to store data in **key-value pairs**.
Each key is unique and is used to access its corresponding value.
### Example:

```python
student = {
    "name": "Ashmita",
    "age": 21,
    "marks": 90
}
print(student["name"])
print(student["marks"])
```

Output:
Ashmita
90

### When to use a dictionary?

1. When we need to store key-value pairs.
2. When we need fast data lookup.
3. When we need to count the frequency of elements.
4. When we need to group related information.

**DSA Example:** Counting how many times each number appears in a list.

```python
numbers = [1, 2, 2, 3, 3, 3]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print(frequency)
```

Output:
{1: 1, 2: 2, 3: 3}

**************************************************************************************************************************************************************************************************************
 2. When should I use a set?

A set is used to store **unique values only.
It automatically removes duplicate elements.

### Example:

```python
numbers = {1, 2, 2, 3, 3, 4}

print(numbers)
```

**Output:**
{1, 2, 3, 4}

### When to use a set?

1. When we want to remove duplicates.
2. When we need to check whether an element exists.
3. When we need to find common elements between two collections.
4. When we need to perform union and intersection operations.

**DSA Example:**

```python
numbers = [10, 20, 20, 30, 30, 40]

unique_numbers = set(numbers)

print(unique_numbers)
```

**Output:**
```text
{10, 20, 30, 40}
```
**********************************************************************************************************************************************************************************************************
 3. Time complexity of lookup in dictionary and set

Both dictionaries and sets provide average-case O(1) lookup time.

| Operation | Average Time Complexity |
|---|---|
| Dictionary lookup | O(1) |
| Dictionary insertion | O(1) |
| Dictionary deletion | O(1) |
| Set lookup | O(1) |
| Set insertion | O(1) |
| Set deletion | O(1) |

**Example: Dictionary lookup**

```python
student = {"name": "Ashmita", "age": 21}

print(student["name"])
```

**Example: Set lookup**

```python
numbers = {10, 20, 30, 40}

print(20 in numbers)
```

Output:
True

Note: O(1) is the average-case complexity. In worst-case collision scenarios, lookup can take O(n).
**************************************************************************************************************************************************************************************************************
 4. Give 4 common DSA problems that use dictionary or set

### Problem 1: Two Sum

Find two numbers whose sum equals the target.

```python
numbers = [2, 7, 11, 15]
target = 9

seen = {}

for i, num in enumerate(numbers):
    required = target - num

    if required in seen:
        print(seen[required], i)
        break

    seen[num] = i
```

**Output:**
```text
0 1
```

Data structure used: Dictionary.

### Problem 2: Find Duplicate Elements

```python
numbers = [1, 2, 3, 2, 4, 3]

seen = set()

for num in numbers:
    if num in seen:
        print(num)
    else:
        seen.add(num)
```

**Output:**
```text
2
3
```

Data structure used: Set.

### Problem 3: Count Frequency of Elements

```python
numbers = [1, 2, 2, 3, 3, 3]

frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

print(frequency)
```

**Output:**
```text
{1: 1, 2: 2, 3: 3}
```

Data structure used: Dictionary.

### Problem 4: Find Common Elements

```python
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]

common = set(list1) & set(list2)

print(common)
```

**Output:**
```text
{3, 4}
```

Data structure used: Set.
**********************************************************************************************************************************************************************************************************
 5. Difference between List and Set

A list and a set are both used to store multiple values in Python, but they have different properties.

| Feature | List | Set |
|---|---|---|
| Syntax | `[ ]` | `{ }` |
| Duplicates | Allowed | Not allowed |
| Order | Maintains insertion order | No guaranteed order |
| Indexing | Supported | Not supported |
| Lookup | O(n) average for membership | O(1) average |
| Modification | Mutable | Mutable |
| Use | Store ordered collections | Store unique values |

### List Example

```python
numbers = [10, 20, 20, 30]

print(numbers)
print(numbers[0])
```

**Output:**
```text
[10, 20, 20, 30]
10
```

### Set Example

```python
numbers = {10, 20, 20, 30}

print(numbers)
```

**Output:**
```text
{10, 20, 30}
```

**Conclusion:**

- Use a dictionary when you need key-value pairs.
- Use a set when you need unique values.
- Use a list when you need an ordered collection that allows duplicates.

Dictionaries and sets are very useful in DSA because they provide fast average-case lookup operations.

  ***************************************************************************************************************************************************************************************************
  *******************************************************************************************************************************************************************************************************
