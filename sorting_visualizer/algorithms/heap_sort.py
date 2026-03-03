"""
堆排序算法
"""
from typing import Generator, List, Tuple


def heap_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    堆排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    arr = arr.copy()
    n = len(arr)
    yield arr, [], [], f"开始堆排序，数组长度: {n}"
    
    def heapify(size: int, root: int):
        """调整堆，使以root为根的子树成为最大堆"""
        nonlocal arr
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2
        
        # 找出根、左子、右子中的最大值
        if left < size:
            yield arr, [largest, left], [], f"比较根 arr[{largest}]={arr[largest]} 和左子 arr[{left}]={arr[left]}"
            if arr[left] > arr[largest]:
                largest = left
        
        if right < size:
            yield arr, [largest, right], [], f"比较当前最大 arr[{largest}]={arr[largest]} 和右子 arr[{right}]={arr[right]}"
            if arr[right] > arr[largest]:
                largest = right
        
        # 如果最大值不是根，交换并递归调整
        if largest != root:
            arr[root], arr[largest] = arr[largest], arr[root]
            yield arr, [], [root, largest], f"交换 arr[{root}]={arr[largest]} 和 arr[{largest}]={arr[root]}"
            
            for state in heapify(size, largest):
                yield state
    
    # 构建最大堆
    yield arr, [], [], f"构建最大堆..."
    
    for i in range(n // 2 - 1, -1, -1):
        yield arr, [], [], f"调整位置 {i} 的子树"
        for state in heapify(n, i):
            yield state
    
    yield arr, [], [], f"最大堆构建完成"
    
    # 逐个提取最大元素
    for i in range(n - 1, 0, -1):
        # 将堆顶（最大值）移到末尾
        arr[0], arr[i] = arr[i], arr[0]
        yield arr, [], [0, i], f"将堆顶 {arr[i]} 移到位置 {i}"
        
        # 调整剩余堆
        yield arr, [], [], f"调整剩余 {i} 个元素的堆"
        for state in heapify(i, 0):
            yield state
        
        yield arr, [], [], f"位置 {i} 已确定最大值 {arr[i]}"
    
    yield arr, [], [], f"排序完成！"
