# Selection Sort

## Overview

In this project, I created a Python program that implements the Selection Sort algorithm.

The program sorts a list of integers in ascending order by repeatedly finding the smallest value and moving it into the correct position in the list.

I also created unit tests to verify the algorithm works correctly for normal cases and edge cases.

---

## Problem

The goal of this assignment was to:

* Implement the Selection Sort algorithm in Python
* Sort a list of integers in ascending order
* Test the algorithm with multiple test cases
* Analyze the time and space complexity
* Discuss the stability of Selection Sort
* Implement an optional descending-order version

---

## Approach

The Selection Sort algorithm works by dividing the list into two sections:

* The sorted portion
* The unsorted portion

During each pass through the list, the algorithm searches the unsorted portion for the smallest value.

Once the smallest value is found, it is swapped into the correct position.

This process repeats until the entire list is sorted.

---

## Code Structure

The project contains two files:

* `selection_sort.py`

  * Contains the Selection Sort implementation
  * Includes both ascending and descending order versions

* `test_selection_sort.py`

  * Contains unit tests using Python's unittest framework

---

## How to Run the Program

To run the program, use:

```bash
python3 selection_sort.py
```

Example output:

```text
Original List:
[64, 25, 12, 22, 11]

Ascending Order:
[11, 12, 22, 25, 64]

Descending Order:
[64, 25, 22, 12, 11]
```

---

## How to Run the Tests

To run the unit tests, use:

```bash
python3 test_selection_sort.py
```

Example output:

```text
.......
----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```

This output shows that all seven test cases passed successfully.

---

## Test Cases

I used Python’s unittest framework to test the program.

### Normal Cases

* Random list of integers
* Already sorted list
* Reverse sorted list
* List with duplicate values

### Edge Cases

* Empty list
* Single element list

### Optional Enhancement

* Descending-order version of Selection Sort

---

## Test Cases and Results

### Random List

Description:

* Tests an unsorted list of integers in random order.

Expected Result:

* The list should be sorted in ascending order.

Actual Result:

* Passed

---

### Already Sorted List

Description:

* Tests a list that is already sorted in ascending order.

Expected Result:

* The list should remain unchanged.

Actual Result:

* Passed

---

### Reverse Sorted List

Description:

* Tests a list sorted in descending order.

Expected Result:

* The list should be rearranged into ascending order.

Actual Result:

* Passed

---

### Duplicate Values

Description:

* Tests a list containing duplicate values.

Expected Result:

* Duplicate values should remain and the list should still sort correctly.

Actual Result:

* Passed

---

### Empty List

Description:

* Tests an empty list.

Expected Result:

* The function should return an empty list without errors.

Actual Result:

* Passed

---

### Single Element List

Description:

* Tests a list with only one value.

Expected Result:

* The same single-element list should be returned.

Actual Result:

* Passed

---

### Descending Order Version

Description:

* Tests the optional descending-order version of Selection Sort.

Expected Result:

* The list should be sorted from largest to smallest.

Actual Result:

* Passed

---

## Detailed Test Results

### Random List

Input:

```python
[64, 25, 12, 22, 11]
```

Expected Output:

```python
[11, 12, 22, 25, 64]
```

Result:

* Passed

---

### Already Sorted List

Input:

```python
[1, 2, 3, 4, 5]
```

Expected Output:

```python
[1, 2, 3, 4, 5]
```

Result:

* Passed

---

### Reverse Sorted List

Input:

```python
[5, 4, 3, 2, 1]
```

Expected Output:

```python
[1, 2, 3, 4, 5]
```

Result:

* Passed

---

### Duplicate Values

Input:

```python
[4, 2, 4, 1, 2]
```

Expected Output:

```python
[1, 2, 2, 4, 4]
```

Result:

* Passed

---

### Empty List

Input:

```python
[]
```

Expected Output:

```python
[]
```

Result:

* Passed

---

### Single Element List

Input:

```python
[10]
```

Expected Output:

```python
[10]
```

Result:

* Passed

---

### Descending Order Version

Input:

```python
[64, 25, 12, 22, 11]
```

Expected Output:

```python
[64, 25, 22, 12, 11]
```

Result:

* Passed

---

## Test Results

All test cases passed successfully.

### Example Ascending Sort

Input:

```python
[64, 25, 12, 22, 11]
```

Output:

```python
[11, 12, 22, 25, 64]
```

### Example Descending Sort

Input:

```python
[64, 25, 12, 22, 11]
```

Output:

```python
[64, 25, 22, 12, 11]
```

---

## Time and Space Complexity

### Time Complexity: O(n²)

Selection Sort uses nested loops.

The outer loop moves through each position in the list.

The inner loop searches the remaining unsorted section for the smallest value.

Because every element is compared multiple times, the overall time complexity is O(n²).

Even if the list is already sorted, the algorithm still performs the same comparisons.

This means the best case, average case, and worst case are all O(n²).

### Space Complexity: O(1)

Selection Sort is considered an in-place sorting algorithm because it only uses a small amount of extra memory for temporary variables during swaps.

The algorithm sorts the original list directly instead of creating a new list.

Because the amount of extra memory does not increase with the size of the input, the space complexity is O(1).

---

## Stability Analysis

Selection Sort is generally considered unstable.

Equal values may change their original order during swapping.

For example, if two equal values exist in different positions, a swap could move one ahead of the other.

Because of this, Selection Sort does not guarantee that duplicate values will remain in their original order after sorting.

---

## Optional Enhancement Discussion

I created an additional version of Selection Sort that sorts the list in descending order.

To do this, I changed the algorithm so it searches for the largest value instead of the smallest value during each pass.

The rest of the algorithm remained mostly the same.

This allowed the list to be sorted from largest to smallest instead of smallest to largest.

---

## Notes

This assignment helped me practice:

* nested loops
* sorting algorithms
* swapping values
* unit testing
* analyzing algorithm efficiency
* working with edge cases

I also learned more about how Selection Sort works internally and why it is less efficient than more advanced sorting algorithms for large datasets.


