"""
插入排序算法
"""
from typing import Generator, List, Tuple


def insertion_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    插入排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    n = len(arr)
    arr = arr.copy()
    
    yield arr, [], [], f"开始插入排序，数组长度: {n}"
    yield arr, [0], [], f"位置 0 的元素 {arr[0]} 已排序"
    
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        yield arr, [i], [], f"取出位置 {i} 的元素 {key}，准备插入到已排序部分"
        
        # 向后移动大于key的元素
        while j >= 0:
            yield arr, [j, j + 1], [], f"比较已排序元素 arr[{j}]={arr[j]} 与待插入元素 {key}"
            
            if arr[j] > key:
                arr[j + 1] = arr[j]
                yield arr, [], [j, j + 1], f"arr[{j}]={arr[j]} > {key}，向后移动到位置 {j+1}"
                j -= 1
            else:
                break
        
        arr[j + 1] = key
        yield arr, [], [j + 1], f"将 {key} 插入到位置 {j + 1}"
        yield arr, [], [], f"第 {i} 轮完成，前 {i+1} 个元素已排序"
    
    yield arr, [], [], f"排序完成！"
