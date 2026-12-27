# Min and Max in Array
def get_min_max(arr):
    smallest = arr[0]
    largest = arr[0]

    for num in arr:
        if num < smallest:
            smallest = num
        elif num > largest:
            largest = num

    return [smallest, largest]


print(get_min_max([1, 4, 3, 5, 8, 6]))