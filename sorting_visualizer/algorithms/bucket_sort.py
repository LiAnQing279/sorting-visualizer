"""
桶排序算法
"""
from typing import Generator, List, Tuple


def bucket_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    桶排序生成器
    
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
    yield arr, [], [], f"开始桶排序，数组长度: {n}"
    
    # 找出范围
    min_val = min(arr)
    max_val = max(arr)
    yield arr, [], [], f"数据范围: [{min_val}, {max_val}]"
    
    # 创建桶
    bucket_count = n  # 桶数量等于元素数量
    bucket_range = (max_val - min_val) / bucket_count if max_val != min_val else 1
    
    buckets = [[] for _ in range(bucket_count)]
    yield arr, [], [], f"创建 {bucket_count} 个桶"
    
    # 分配元素到桶
    for i, num in enumerate(arr):
        if max_val == min_val:
            bucket_idx = 0
        else:
            bucket_idx = int((num - min_val) / bucket_range)
            bucket_idx = min(bucket_idx, bucket_count - 1)  # 处理最大值
        
        buckets[bucket_idx].append(num)
        yield arr, [i], [], f"将 {num} 分配到桶 {bucket_idx}"
    
    yield arr, [], [], f"分配完成: {[len(b) for b in buckets]} 个元素在各个桶中"
    
    # 对每个桶排序并合并
    result = []
    for i, bucket in enumerate(buckets):
        if bucket:
            yield arr, [], [], f"排序桶 {i}: {bucket}"
            bucket.sort()  # 使用内置排序
            result.extend(bucket)
            yield arr, [], list(range(len(result) - len(bucket), len(result))), \
                f"桶 {i} 排序后: {bucket}，已添加到结果"
    
    # 更新原数组
    for i in range(n):
        arr[i] = result[i]
    
    yield arr, [], [], f"排序完成！"
