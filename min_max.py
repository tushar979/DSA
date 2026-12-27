# Min and Max in Array
def min_max(arr):
    smallest = arr[0]
    largest = arr[0]

    for num in arr:
        if num < smallest:
            smallest = num
        elif num > largest:
            largest = num

    return [smallest, largest]


print(min_max([3, 5, 1, 8, 2]))  # [1, 8]