# ============================================================
# File: loops_and_functions.py
# Topic: Loops and Functions (very important for DSA)
# ============================================================

# for loop using range
for i in range(5):
    print(i)        # prints 0 1 2 3 4

# while loop
count = 0
while count < 3:
    print("count:", count)
    count += 1

# Simple function
def add(a, b):
    return a + b

print(add(5, 7))

# Function that finds maximum in a list
def find_max(arr):
    if not arr:                 # handle empty list
        return None
    max_val = arr[0]
    for num in arr:
        if num > max_val:
            max_val = num
    return max_val

print(find_max([3, 9, 1, 7, 4]))

# -------------------- Practice Exercise --------------------
# Write a function that takes a list and returns the sum of even numbers only


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am learning DSA from scratch using Python.
Explain the code in loops_and_functions.py step by step.

Please also explain:
1. Difference between for loop and while loop
2. Why do we write functions in DSA problems?
3. How does the find_max function work?
4. Give me 5 practice problems on loops + functions that help in DSA.
5. Common mistakes while writing functions.
"""
*************************************************************************************************************************************************************************************************************************
******************************************************************************************************************************************************************************************************************
# Loops and Functions in Python – Answers

1. Difference between for loop and while loop

Both `for` and `while` loops are used to repeat a block of code.

### For Loop

- Used when we know how many times we want to repeat the code.
- It iterates over a sequence or range of values.

Example:

```python
for i in range(5):
    print(i)
```

Output:

```text
0
1
2
3
4
```

### While Loop

- Used when we want to repeat code until a condition becomes False.
- The number of iterations may not be known in advance.

Example:

```python
count = 0

while count < 3:
    print(count)
    count += 1
```

Output:

```text
0
1
2
```

### Difference between for and while loop

| Feature | For Loop | While Loop |
|---|---|---|
| Usage | Iterating over a sequence | Repeating while a condition is True |
| Iterations | Usually known | May be unknown |
| Condition | Controlled by sequence or range | Controlled by a condition |
| Risk | Less chance of infinite loop | Can cause infinite loop |
| Example | Printing numbers 1 to 10 | Running until user enters a correct password |
***************************************************************************************************************************************************************************************************************
 2. Why do we write functions in DSA problems?

A function is a reusable block of code that performs a particular task.

We use functions in DSA because:

1. Code reusability – We can use the same function multiple times.
2. Easy debugging – Errors can be identified easily.
3. Code readability – Programs become easier to understand.
4. Modularity – Large programs can be divided into smaller parts.
5. Easy testing – We can test each function separately.

### Example:

```python
def add(a, b):
    return a + b

result = add(5, 7)

print(result)
```

Output:

```text
12
```

Here:
- `def` is used to define a function.
- `add` is the function name.
- `a` and `b` are parameters.
- `return` sends the result back.

Functions are useful in DSA problems such as searching, sorting, finding maximum numbers, and calculating sums.
***************************************************************************************************************************************************************************************************************
3. How does the find_max function work?

The `find_max()` function finds the largest number in a list.

### Code:

```python
def find_max(arr):
    if not arr:
        return None

    max_val = arr[0]

    for num in arr:
        if num > max_val:
            max_val = num

    return max_val

print(find_max([3, 9, 1, 7, 4]))
```

Output:

```text
9
```

### Step-by-step explanation:

1. `def find_max(arr):` – Defines a function that accepts a list.
2. `if not arr:` – Checks whether the list is empty.
3. `return None` – Returns None if the list has no elements.
4. `max_val = arr[0]` – Assumes the first element is the largest.
5. `for num in arr:` – Checks every element in the list.
6. `if num > max_val:` – Compares the current number with the maximum value.
7. `max_val = num` – Updates the maximum value if a larger number is found.
8. `return max_val` – Returns the largest number.

### Dry Run:

Input:

```python
[3, 9, 1, 7, 4]
```

| Step | Current number | Maximum value |
|---|---:|---:|
| Initial | - | 3 |
| 1 | 3 | 3 |
| 2 | 9 | 9 |
| 3 | 1 | 9 |
| 4 | 7 | 9 |
| 5 | 4 | 9 |

Final Answer: **9**

Time Complexity: O(n), because the function checks every element once.

Space Complexity: O(1), because it uses only a fixed amount of extra space.
***************************************************************************************************************************************************************************************************************
 4. Give me 5 practice problems on loops and functions that help in DSA.

### Problem 1: Sum of Even Numbers

Write a function that returns the sum of even numbers in a list.

```python
def sum_even(arr):
    total = 0

    for num in arr:
        if num % 2 == 0:
            total += num

    return total

print(sum_even([1, 2, 3, 4, 5, 6]))
```

Output:

```text
12
```

### Problem 2: Find the Factorial of a Number

Factorial is the product of all positive integers from 1 to n.

Example: 5! = 5 × 4 × 3 × 2 × 1 = 120.

```python
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

print(factorial(5))
```

Output:

```text
120
```

### Problem 3: Count the Number of Digits

Write a function to count how many digits are present in a number.

```python
def count_digits(n):
    n = abs(n)

    if n == 0:
        return 1

    count = 0

    while n > 0:
        count += 1
        n //= 10

    return count

print(count_digits(12345))
```

Output:

```text
5
```

### Problem 4: Reverse a Number

Write a function to reverse the digits of a number.

```python
def reverse_number(n):
    sign = -1 if n < 0 else 1
    n = abs(n)
    reverse = 0

    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n //= 10

    return sign * reverse

print(reverse_number(1234))
```

Output:

```text
4321
```

### Problem 5: Check Prime Number

A prime number is a number greater than 1 that has exactly two factors: 1 and itself.

```python
def is_prime(n):
    if n <= 1:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True

print(is_prime(7))
```

Output:

```text
True
```
***************************************************************************************************************************************************************************************************************
 5. Common mistakes while writing functions

Beginners commonly make these mistakes:

1. Forgetting the colon (`:`) after the function definition.
2. Using incorrect indentation inside a function.
3. Forgetting to call the function after defining it.
4. Confusing `print()` and `return`.
5. Forgetting to pass the required arguments.
6. Using a variable before defining it.
7. Creating an infinite loop by not updating the while loop condition.
8. Forgetting to handle empty lists or special input cases.

### Example of print() vs return

Using print():

```python
def add(a, b):
    print(a + b)

add(5, 7)
```

Using return():

```python
def add(a, b):
    return a + b

result = add(5, 7)
print(result)
```

Both display:

```text
12
```

However, `return` sends the result back so it can be reused in other calculations.

## Conclusion

Loops help us repeat instructions, while functions help us organise and reuse code. Both are essential concepts in Data Structures and Algorithms (DSA) and technical interviews.
***************************************************************************************************************************************************************************************************************
***************************************************************************************************************************************************************************************************************8

