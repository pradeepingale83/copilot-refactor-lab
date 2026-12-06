def bubble_sort(items):
    """Return a new list with items arranged in ascending order.

    Args:
        items: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    # This function has been refactored.
    result = list(items)

    end = len(result)
    while end > 1:
        last_swap = 0
        for j in range(1, end):
            if result[j - 1] > result[j]:
                result[j - 1], result[j] = result[j], result[j - 1]
                last_swap = j

        if last_swap == 0:
            break
        end = last_swap

    return result


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each value squared.
    """
    # This function has been simplified.
    return sum(number ** 2 for number in numbers)
