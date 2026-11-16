from random import choice


def quicksort(nums: list) -> list:
    nums = list(map(float, nums))
    # если длина списка <= 1, то он очевидно отсортирован
    if len(nums) <= 1:
        return nums

    elem = choice(nums)
    result = [[], [], []]

    # делим список на три части -- меньше опорного элемента, равные ему, и больше него
    for i in nums:
        if i < elem:
            result[0].append(i)
        elif i == elem:
            result[1].append(i)
        else:
            result[2].append(i)

    left = result[0]
    elems = result[1]
    right = result[2]

    # рекурсивно сортируем левую и правую части
    left = quicksort(left)
    right = quicksort(right)

    return left + elems + right


def binary_search(nums: list, to_find: int | float) -> int | None:
    nums = list(map(float, nums))
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        elem = nums[mid]
        if elem == to_find:
            return mid
        elif to_find > elem:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def filtration(nums: list, condition: str) -> list:
    """Filter a list
    Args:
        nums: the list
        condition: to filter the nums list (even, odd, positive, zero, negative, float, int)
    Returns:
        filtered list
    """
    nums = list(map(float, nums))
    if condition.lower().strip() not in (
        "even",
        "odd",
        "positive",
        "zero",
        "negative",
        "float",
        "int",
    ):
        raise ValueError("Unknown condition")

    match condition:
        case "even":
            nums = [i for i in nums if i % 2 == 0]
        case "odd":
            nums = [i for i in nums if i % 2]
        case "positive":
            nums = [i for i in nums if i > 0]
        case "zero":
            nums = [i for i in nums if i == 0]
        case "negative":
            nums = [i for i in nums if i < 0]
        case "float":
            nums = [i for i in nums if int(i) != i]
        case "int":
            nums = [i for i in nums if int(i) == i]

    return nums
