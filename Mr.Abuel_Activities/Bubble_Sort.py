def bubble_sort(array, ascending=True):
    n = len(array)

    for i in range(n):
        swapped = False

        for j in range(n - i - 1):
            if (ascending and array[j] > array[j + 1]) or (not ascending and array[j] < array[j + 1]):
                array[j], array[j + 1] = array[j + 1], array[j]
                swapped = True

        if not swapped:
            break

    return array


array = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
print("Original Array:", array)

order = input("Sort in ascending order? (Y/N): ").strip().lower()
ascending = (order == "Y")

print("Sorted Array:", bubble_sort(array.copy(), ascending))