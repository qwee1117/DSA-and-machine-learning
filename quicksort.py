"""快速排序算法"""
from time import sleep


def partition(array, low, high):
    """顺序交换，返回索引"""
    pivot = array[high]
    i = low - 1
    for j in range(low, high):
        if array[j] <= pivot:
            i += 1
            array[i], array[j] = array[j], array[i]
        array[i + 1], array[j] = array[j], array[i + 1]
        print(array, end='\r')
        sleep(1)
    return i + 1


def quick_sort(array, low=0, high=None):
    """排序递归函数"""
    if high is None:
        high = len(array) - 1

    if low < high:
        pivot_index = partition(array, low, high)
        quick_sort(array, low, pivot_index - 1)
        quick_sort(array, pivot_index + 1, high)
    return array


lists = [42, 54, 56, 67, 78, 92, 43]
print(quick_sort(lists))
