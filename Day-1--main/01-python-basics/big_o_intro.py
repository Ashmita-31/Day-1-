# ============================================================
# File: big_o_intro.py
# Topic: Introduction to Big O Notation
# ============================================================

# Big O tells us how the running time grows when input size increases.

# O(1) - Constant time
def get_first(arr):
    return arr[0]           # always takes same time, no matter the size

# O(n) - Linear time
def print_all(arr):
    for item in arr:        # time grows linearly with size of arr
        print(item)

# O(n²) - Quadratic time
def print_pairs(arr):
    for i in arr:
        for j in arr:       # nested loop → n * n operations
            print(i, j)

# Simple rule of thumb:
# - Single loop → usually O(n)
# - Nested loops → usually O(n²)
# - Dividing problem in half each time → O(log n)

print("Just understand the idea for now. We will see more examples later.")


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a complete beginner learning DSA.
Explain Big O notation in the simplest possible way using the examples in big_o_intro.py.

Also cover:
1. What does O(1), O(n), O(n²), O(log n) mean in simple words?
2. Why do we care about Big O in interviews?
3. Give real life examples of each complexity
4. How to find Big O of a code by looking at loops
5. Common mistakes beginners make while calculating time complexity
"""


******************************************************************************************************************************************************************************************************************
*********************************************************************************************************************************************************************************************************************
# Big O Notation – Answers

## 1. What do O(1), O(n), O(n²), and O(log n) mean in simple words?

**O(1) – Constant Time**

- The execution time remains approximately constant regardless of input size.
- Example: Accessing the first element of an array.

``` python
def get_first(arr):
    return arr[0]
```

**O(n) – Linear Time**

- Execution time increases proportionally with input size.
- Example: Printing every element using a single loop.

``` python
def print_all(arr):
    for item in arr:
        print(item)
```

**O(n²) – Quadratic Time**

- The number of operations grows approximately as n × n.
- Example: Two nested loops.

``` python
def print_pairs(arr):
    for i in arr:
        for j in arr:
            print(i, j)
```

**O(log n) – Logarithmic Time**

- The input size is reduced by half in each step.
- Example: Binary Search.
*************************************************************************************************************************************************************************
## 2. Why do we care about Big O in interviews?

Big O notation is important in technical interviews because:

1. It helps us understand code efficiency.
2. It helps us identify slow algorithms.
3. It helps us improve program performance.
4. It helps us handle large amounts of data.
5. Interviewers use it to evaluate problem-solving skills.

**Example:** Linear search takes O(n), whereas binary search takes O(log n) on a sorted list.
******************************************************************************************************************************************************************************
## 3. Give real-life examples of each complexity.

| Complexity | Real-life example |
| --- | --- |
| O(1) | Picking the first book from a shelf |
| O(n) | Checking every student's attendance |
| O(n²) | Comparing every student with every other student |
| O(log n) | Finding a word in a dictionary by repeatedly dividing the pages in half |
****************************************************************************************************************************************************************************
## 4. How do we find Big O of code by looking at loops?

We can identify time complexity by examining the loops and operations.

**Example 1: No loop**

``` python
print(arr[0])
```

Time Complexity: O(1)

**Example 2: Single loop**

``` python
for i in range(n):
    print(i)
```

Time Complexity: O(n)

**Example 3: Nested loops**

``` python
for i in range(n):
    for j in range(n):
        print(i, j)
```

Time Complexity: O(n²)

**Example 4: Three nested loops**

``` python
for i in range(n):
    for j in range(n):
        for k in range(n):
            print(i, j, k)
```

Time Complexity: O(n³)

**Example 5: Repeated division**

``` python
while n > 1:
    n = n // 2
```

Time Complexity: O(log n)

**Important rules:**

- Single loop → Usually O(n).
- Two nested loops → Usually O(n²).
- Three nested loops → Usually O(n³).
- Repeatedly dividing by 2 → O(log n).
- Direct array access → O(1).
- Two separate loops → O(n), not O(n²).
******************************************************************************************************************************************************************
## 5\. What are common mistakes beginners make while calculating time complexity?

1. Thinking O(1) means the program takes exactly one second.
2. Confusing two separate loops with nested loops.
3. Forgetting to count the number of iterations.
4. Thinking Big O measures exact execution time.
5. Confusing O(n) with O(log n).
6. Ignoring input size when analysing code.
7. Assuming every nested loop automatically has O(n²) complexity without checking its iteration count.

**Conclusion:**

Big O notation helps us understand how efficiently an algorithm works as the input size increases. It is an important concept in Data Structures and Algorithms (DSA) and technical interviews.
**************************************************************************************************************************************************************************************************************
******************************************************************************************************************************************************************************************************************
