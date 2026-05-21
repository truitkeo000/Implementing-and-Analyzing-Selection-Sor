"""
File: selection_sort.py
Author: Keona Truitt
Course: AD 325
Description:
This program implements the Selection Sort algorithm.
The program sorts a list of integers in ascending order.
"""


def selection_sort(numbers):
    # Loop through the entire list
    for i in range(len(numbers)):

        # Assume the current position has the smallest value
        min_index = i

        # Search the rest of the list for a smaller value
        for j in range(i + 1, len(numbers)):
            if numbers[j] < numbers[min_index]:
                min_index = j

        # Swap the current value with the smallest value found
        numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

    return numbers


def selection_sort_descending(numbers):
    # Loop through the list
    for i in range(len(numbers)):

        # Assume the current position has the largest value
        max_index = i

        # Search for a larger value
        for j in range(i + 1, len(numbers)):
            if numbers[j] > numbers[max_index]:
                max_index = j

        # Swap values
        numbers[i], numbers[max_index] = numbers[max_index], numbers[i]

    return numbers


# Example usage
if __name__ == "__main__":

    random_numbers = [64, 25, 12, 22, 11]

    print("Original List:")
    print(random_numbers)

    sorted_numbers = selection_sort(random_numbers.copy())

    print("\nAscending Order:")
    print(sorted_numbers)

    descending_numbers = selection_sort_descending(random_numbers.copy())

    print("\nDescending Order:")
    print(descending_numbers)
