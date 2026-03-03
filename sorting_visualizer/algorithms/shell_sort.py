"""
希尔排序算法
"""
from typing import Generator, List, Tuple


def shell_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    希尔排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]: 
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
    arr = arr.copy()
    n = len(arr)
    yield arr, [], [], f"开始希尔排序，数组长度: {n}"
    
    # 使用 Knuth 序列
    gap = 1
    while gap < n // 3:
        gap = 3 * gap + 1
    
    yield arr, [], [], f"初始间隔: {gap} (Knuth序列)"
    
    while gap > 0:
        yield arr, [], [], f"间隔为 {gap} 的排序开始"
        
        for i in range(gap, n):
            temp = arr[i]
            j = i
            yield arr, [i], [], f"取出位置 {i} 的元素 {temp}，准备插入"
            
            # 对每个间隔分组进行插入排序
            while j >= gap:
                yield arr, [j - gap, j], [], f"比较 arr[{j-gap}]={arr[j-gap]} 和待插入元素 {temp}"
                
                if arr[j - gap] > temp:
                    arr[j] = arr[j - gap]
                    yield arr, [], [j, j - gap], f"arr[{j-gap}]={arr[j-gap]} > {temp}，向后移动到位置 {j}"
                    j -= gap
                else:
                    break
            
            arr[j] = temp
            if j != i:
                yield arr, [], [j], f"将 {temp} 插入到位置 {j}"
        
        yield arr, [], [], f"间隔 {gap} 的排序完成"
        gap //= 3
        if gap > 0:
            yield arr, [], [], f"缩小间隔到: {gap}"
    
    yield arr, [], [], f"排序完成！"
