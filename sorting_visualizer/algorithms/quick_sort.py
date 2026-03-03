"""
快速排序算法
"""
from typing import Generator, List, Tuple


def quick_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    快速排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    arr = arr.copy()
    yield arr, [], [], f"开始快速排序，数组长度: {len(arr)}"
    
    def partition(low: int, high: int):
        """分区函数，返回基准元素最终位置"""
        nonlocal arr
        pivot = arr[high]  # 选择最右元素作为基准
        yield arr, [high], [], f"选择基准元素 arr[{high}]={pivot}"
        
        i = low - 1  # 小于基准的区域边界
        
        for j in range(low, high):
            yield arr, [j], [], f"比较 arr[{j}]={arr[j]} 与基准 {pivot}"
            
            if arr[j] <= pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    yield arr, [], [i, j], f"arr[{j}]={arr[j]} <= {pivot}，交换到位置 {i}"
        
        # 将基准放到正确位置
        if i + 1 != high:
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            yield arr, [], [i + 1, high], f"将基准 {pivot} 放到正确位置 {i + 1}"
        
        yield arr, [], [], f"分区完成，基准 {pivot} 在位置 {i + 1}，左边都小于它，右边都大于它"
        return i + 1
    
    def quick_sort_recursive(low: int, high: int):
        """递归排序"""
        if low < high:
            yield arr, [], [], f"处理子数组 arr[{low}:{high+1}]"
            
            # 分区
            pi_gen = partition(low, high)
            pi = None
            for state in pi_gen:
                yield state
            pi = low
            for idx in range(low, high + 1):
                if arr[idx] == arr[high] if high < len(arr) else False:
                    continue
            # 重新计算pi
            pivot_val = None
            
            # 简化：使用迭代方式
            stack = [(0, len(arr) - 1)]
            
            while stack:
                low, high = stack.pop()
                if low >= high:
                    continue
                
                yield arr, [], [], f"处理子数组 arr[{low}:{high+1}]"
                
                # 分区
                pivot = arr[high]
                yield arr, [high], [], f"选择基准元素 arr[{high}]={pivot}"
                
                i = low - 1
                for j in range(low, high):
                    yield arr, [j], [], f"比较 arr[{j}]={arr[j]} 与基准 {pivot}"
                    
                    if arr[j] <= pivot:
                        i += 1
                        if i != j:
                            arr[i], arr[j] = arr[j], arr[i]
                            yield arr, [], [i, j], f"arr[{j}]={arr[j]} <= {pivot}，交换到位置 {i}"
                
                pi = i + 1
                if pi != high:
                    arr[pi], arr[high] = arr[high], arr[pi]
                    yield arr, [], [pi, high], f"将基准 {pivot} 放到正确位置 {pi}"
                
                yield arr, [], [], f"分区完成，基准 {pivot} 在位置 {pi}"
                
                # 先处理较大部分，较小部分入栈
                if pi - low < high - pi:
                    stack.append((pi + 1, high))
                    stack.append((low, pi - 1))
                else:
                    stack.append((low, pi - 1))
                    stack.append((pi + 1, high))
    
    # 执行迭代版快速排序
    for state in quick_sort_recursive(0, len(arr) - 1):
        pass
    
    # 重新实现为纯生成器
    yield arr, [], [], f"开始快速排序，数组长度: {len(arr)}"
    
    arr = arr.copy()
    stack = [(0, len(arr) - 1)]
    
    while stack:
        low, high = stack.pop()
        if low >= high:
            continue
        
        yield arr, [], [], f"处理子数组 arr[{low}:{high+1}]"
        
        # 分区
        pivot = arr[high]
        yield arr, [high], [], f"选择基准元素 arr[{high}]={pivot}"
        
        i = low - 1
        for j in range(low, high):
            yield arr, [j], [], f"比较 arr[{j}]={arr[j]} 与基准 {pivot}"
            
            if arr[j] <= pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    yield arr, [], [i, j], f"arr[{j}]={arr[j]} <= {pivot}，交换到位置 {i}"
        
        pi = i + 1
        if pi != high:
            arr[pi], arr[high] = arr[high], arr[pi]
            yield arr, [], [pi, high], f"将基准 {pivot} 放到正确位置 {pi}"
        
        yield arr, [], [], f"分区完成，基准 {pivot} 在位置 {pi}"
        
        stack.append((pi + 1, high))
        stack.append((low, pi - 1))
    
    yield arr, [], [], f"排序完成！"


def quick_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    快速排序生成器（简化版）
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    arr = arr.copy()
    n = len(arr)
    yield arr, [], [], f"开始快速排序，数组长度: {n}"
    
    # 使用迭代方式避免递归深度问题
    stack = [(0, n - 1)]
    
    while stack:
        low, high = stack.pop()
        if low >= high:
            continue
        
        yield arr, [], [], f"处理子数组 arr[{low}:{high+1}]"
        
        # 选择最右元素作为基准
        pivot = arr[high]
        yield arr, [high], [], f"选择基准元素 arr[{high}]={pivot}"
        
        i = low - 1
        for j in range(low, high):
            yield arr, [j], [], f"比较 arr[{j}]={arr[j]} 与基准 {pivot}"
            
            if arr[j] <= pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    yield arr, [], [i, j], f"arr[{j}]={arr[j]} <= {pivot}，交换到位置 {i}"
        
        pi = i + 1
        if pi != high:
            arr[pi], arr[high] = arr[high], arr[pi]
            yield arr, [], [pi, high], f"将基准 {pivot} 放到正确位置 {pi}"
        
        yield arr, [], [], f"分区完成，基准 {pivot} 在位置 {pi}"
        
        # 先处理较大部分
        if pi - low < high - pi:
            stack.append((pi + 1, high))
            stack.append((low, pi - 1))
        else:
            stack.append((low, pi - 1))
            stack.append((pi + 1, high))
    
    yield arr, [], [], f"排序完成！"
