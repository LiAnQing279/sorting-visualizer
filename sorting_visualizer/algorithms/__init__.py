"""
排序算法模块
包含10种排序算法的实现，每种算法都是生成器函数，
yield每一步的状态用于可视化
"""

from .bubble_sort import bubble_sort
from .selection_sort import selection_sort
from .insertion_sort import insertion_sort
from .quick_sort import quick_sort
from .merge_sort import merge_sort
from .heap_sort import heap_sort
from .shell_sort import shell_sort
from .counting_sort import counting_sort
from .radix_sort import radix_sort
from .bucket_sort import bucket_sort

__all__ = [
    "bubble_sort",
    "selection_sort",
    "insertion_sort",
    "quick_sort",
    "merge_sort",
    "heap_sort",
    "shell_sort",
    "counting_sort",
    "radix_sort",
    "bucket_sort",
]

# 算法元信息
ALGORITHM_INFO = {
    "bubble_sort": {
        "name": "冒泡排序",
        "name_en": "Bubble Sort",
        "time_complexity": "O(n²)",
        "space_complexity": "O(1)",
        "stable": True,
        "description": "通过重复遍历列表，比较相邻元素并交换，使较大元素逐渐'冒泡'到末尾。",
    },
    "selection_sort": {
        "name": "选择排序",
        "name_en": "Selection Sort",
        "time_complexity": "O(n²)",
        "space_complexity": "O(1)",
        "stable": False,
        "description": "每次从未排序部分选择最小元素，放到已排序部分的末尾。",
    },
    "insertion_sort": {
        "name": "插入排序",
        "name_en": "Insertion Sort",
        "time_complexity": "O(n²)",
        "space_complexity": "O(1)",
        "stable": True,
        "description": "将元素逐个插入到已排序部分的适当位置，类似整理扑克牌。",
    },
    "quick_sort": {
        "name": "快速排序",
        "name_en": "Quick Sort",
        "time_complexity": "O(n log n)",
        "space_complexity": "O(log n)",
        "stable": False,
        "description": "选择基准元素，将数组分为小于和大于基准的两部分，递归排序。",
    },
    "merge_sort": {
        "name": "归并排序",
        "name_en": "Merge Sort",
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "stable": True,
        "description": "将数组递归分成两半，分别排序后合并。分治策略的典型应用。",
    },
    "heap_sort": {
        "name": "堆排序",
        "name_en": "Heap Sort",
        "time_complexity": "O(n log n)",
        "space_complexity": "O(1)",
        "stable": False,
        "description": "利用堆数据结构，先建立最大堆，然后逐个取出堆顶元素。",
    },
    "shell_sort": {
        "name": "希尔排序",
        "name_en": "Shell Sort",
        "time_complexity": "O(n log n) ~ O(n²)",
        "space_complexity": "O(1)",
        "stable": False,
        "description": "插入排序的改进版，通过设置间隔分组排序，逐渐缩小间隔至1。",
    },
    "counting_sort": {
        "name": "计数排序",
        "name_en": "Counting Sort",
        "time_complexity": "O(n + k)",
        "space_complexity": "O(k)",
        "stable": True,
        "description": "适用于整数范围已知的情况，统计每个值的出现次数。",
    },
    "radix_sort": {
        "name": "基数排序",
        "name_en": "Radix Sort",
        "time_complexity": "O(d(n + k))",
        "space_complexity": "O(n + k)",
        "stable": True,
        "description": "按位数从低到高，对每个位数进行计数排序。",
    },
    "bucket_sort": {
        "name": "桶排序",
        "name_en": "Bucket Sort",
        "time_complexity": "O(n + k)",
        "space_complexity": "O(n + k)",
        "stable": True,
        "description": "将数据分配到多个桶中，每个桶单独排序后合并。",
    },
}
