"""
选择排序算法
"""
from typing import Generator, List, Tuple


def selection_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    选择排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    n = len(arr)
    arr = arr.copy()
    
    yield arr, [], [], f"开始选择排序，数组长度: {n}"
    
    for i in range(n):
        min_idx = i
        yield arr, [i], [], f"第 {i + 1} 轮：假设位置 {i} 的元素 {arr[i]} 为最小值"
        
        # 在未排序部分找最小值
        for j in range(i + 1, n):
            yield arr, [min_idx, j], [], f"比较当前最小值 arr[{min_idx}]={arr[min_idx]} 和 arr[{j}]={arr[j]}"
            
            if arr[j] < arr[min_idx]:
                min_idx = j
                yield arr, [min_idx], [], f"发现更小值 arr[{j}]={arr[j]}，更新最小值索引为 {j}"
        
        # 交换最小值到正确位置
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            yield arr, [], [i, min_idx], f"交换 arr[{i}]={arr[min_idx]} 和 arr[{min_idx}]={arr[i]}"
        else:
            yield arr, [], [], f"位置 {i} 已经是正确的最小值"
        
        yield arr, [], [], f"第 {i + 1} 轮完成，位置 {i} 已确定最小值 {arr[i]}"
    
    yield arr, [], [], f"排序完成！"
