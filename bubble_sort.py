"""冒泡排序示例。

冒泡排序（Bubble Sort）是一种简单的排序算法：
它重复地遍历要排序的列表，依次比较相邻的两个元素，
如果顺序错误就交换它们，直到没有需要交换的元素为止。
"""

from typing import TypeVar

# 泛型参数：允许排序任意可比较元素（int / float / str 等）
T = TypeVar("T")


def bubble_sort(arr: list[T]) -> list[T]:
    """对列表 arr 进行原地冒泡排序（升序），返回排序后的列表。"""
    n = len(arr)
    for i in range(n - 1):
        # 标记本轮是否发生过交换，用于提前退出优化
        swapped = False
        # 每轮结束后，最大的元素会"冒泡"到末尾，所以无需再比较已排序部分
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        # 如果本轮没有发生交换，说明列表已经有序，提前结束
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    # 示例：对一组整数排序
    data = [64, 34, 25, 12, 22, 11, 90]
    print("排序前:", data)
    bubble_sort(data)
    print("排序后:", data)

    # 示例：对字符串排序（按字母顺序）
    words = ["banana", "apple", "cherry", "date"]
    print("单词排序前:", words)
    bubble_sort(words)
    print("单词排序后:", words)
