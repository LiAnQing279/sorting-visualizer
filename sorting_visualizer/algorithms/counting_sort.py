"""
计数排序算法
"""
from typing import Generator, List, Tuple


def counting_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    计数排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    if not arr:
        yield [], [], [], "空数组，无需排序"
        return
    
    arr = arr.copy()
    n = len(arr)
    yield arr, [], [], f"开始计数排序，数组长度: {n}"
    
    # 找出范围
    min_val = min(arr)
    max_val = max(arr)
    yield arr, [], [], f"数据范围: [{min_val}, {max_val}]"
    
    # 创建计数数组
    range_size = max_val - min_val + 1
    count = [0] * range_size
    yield arr, [], [], f"创建计数数组，大小: {range_size}"
    
    # 统计每个元素出现次数
    for i, num in enumerate(arr):
        count[num - min_val] += 1
        yield arr, [i], [], f"统计元素 {num}，计数数组位置 {num - min_val} = {count[num - min_val]}"
    
    yield arr, [], [], f"统计完成: {count}"
    
    # 计算累积计数
    for i in range(1, range_size):
        count[i] += count[i - 1]
    
    yield arr, [], [], f"累积计数: {count}"
    
    # 构建输出数组
    output = [0] * n
    for i in range(n - 1, -1, -1):
        num = arr[i]
        pos = count[num - min_val] - 1
        output[pos] = num
        count[num - min_val] -= 1
        yield output, [], [pos], f"将 {num} 放入位置 {pos}（从后向前保证稳定性）"
    
    # 复制回原数组
    for i in range(n):
        arr[i] = output[i]
    
    yield arr, [], [], f"排序完成！"
