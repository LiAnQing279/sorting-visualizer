"""
归并排序算法
"""
from typing import Generator, List, Tuple


def merge_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    归并排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    arr = arr.copy()
    n = len(arr)
    yield arr, [], [], f"开始归并排序，数组长度: {n}"
    
    def merge(left: int, mid: int, right: int):
        """合并两个有序子数组"""
        nonlocal arr
        left_arr = arr[left:mid + 1]
        right_arr = arr[mid + 1:right + 1]
        
        yield arr, list(range(left, mid + 1)) + list(range(mid + 1, right + 1)), [], \
            f"合并 arr[{left}:{mid+1}]={left_arr} 和 arr[{mid+1}:{right+1}]={right_arr}"
        
        i = j = 0
        k = left
        
        while i < len(left_arr) and j < len(right_arr):
            yield arr, [left + i, mid + 1 + j], [], \
                f"比较 left[{i}]={left_arr[i]} 和 right[{j}]={right_arr[j]}"
            
            if left_arr[i] <= right_arr[j]:
                arr[k] = left_arr[i]
                yield arr, [], [k], f"选择左边元素 {left_arr[i]}，放入位置 {k}"
                i += 1
            else:
                arr[k] = right_arr[j]
                yield arr, [], [k], f"选择右边元素 {right_arr[j]}，放入位置 {k}"
                j += 1
            k += 1
        
        while i < len(left_arr):
            arr[k] = left_arr[i]
            yield arr, [], [k], f"复制剩余左边元素 {left_arr[i]} 到位置 {k}"
            i += 1
            k += 1
        
        while j < len(right_arr):
            arr[k] = right_arr[j]
            yield arr, [], [k], f"复制剩余右边元素 {right_arr[j]} 到位置 {k}"
            j += 1
            k += 1
        
        yield arr, [], [], f"合并完成，arr[{left}:{right+1}]={arr[left:right+1]}"
    
    # 自底向上归并
    size = 1
    while size < n:
        yield arr, [], [], f"当前子数组大小: {size}"
        
        for left in range(0, n, 2 * size):
            mid = min(left + size - 1, n - 1)
            right = min(left + 2 * size - 1, n - 1)
            
            if mid < right:
                for state in merge(left, mid, right):
                    yield state
        
        size *= 2
    
    yield arr, [], [], f"排序完成！"
