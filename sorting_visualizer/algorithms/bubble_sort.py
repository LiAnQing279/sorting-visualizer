"""
冒泡排序算法
"""
from typing import Generator, List, Tuple


def bubble_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    冒泡排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    n = len(arr)
    arr = arr.copy()  # 不修改原数组
    
    yield arr, [], [], f"开始冒泡排序，数组长度: {n}"
    
    for i in range(n):
        swapped = False
        yield arr, [], [], f"第 {i + 1} 轮遍历开始"
        
        for j in range(0, n - i - 1):
            # 比较相邻元素
            yield arr, [j, j + 1], [], f"比较 arr[{j}]={arr[j]} 和 arr[{j+1}]={arr[j+1]}"
            
            if arr[j] > arr[j + 1]:
                # 交换
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                yield arr, [], [j, j + 1], f"交换: {arr[j+1]} 和 {arr[j]}，因为 {arr[j+1]} > {arr[j]}"
        
        if not swapped:
            yield arr, [], [], f"本轮无交换，数组已有序，提前结束"
            break
        
        yield arr, [], [], f"第 {i + 1} 轮完成，最大的 {arr[n-i-1]} 已冒泡到位置 {n-i-1}"
    
    yield arr, [], [], f"排序完成！"
