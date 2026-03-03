"""
基数排序算法
"""
from typing import Generator, List, Tuple


def radix_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    基数排序生成器（LSD，最低位优先）
    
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
    yield arr, [], [], f"开始基数排序，数组长度: {n}"
    
    # 处理负数：分离正负
    has_negative = any(x < 0 for x in arr)
    if has_negative:
        negatives = [-x for x in arr if x < 0]
        positives = [x for x in arr if x >= 0]
        yield arr, [], [], f"检测到负数，分离处理"
    else:
        negatives = []
        positives = arr.copy()
    
    def counting_sort_by_digit(array: List[int], exp: int) -> List[int]:
        """按特定位进行计数排序"""
        if not array:
            return []
        
        n = len(array)
        output = [0] * n
        count = [0] * 10
        
        # 统计每个数字出现次数
        for num in array:
            digit = (num // exp) % 10
            count[digit] += 1
        
        # 计算累积计数
        for i in range(1, 10):
            count[i] += count[i - 1]
        
        # 构建输出数组
        for i in range(n - 1, -1, -1):
            digit = (array[i] // exp) % 10
            output[count[digit] - 1] = array[i]
            count[digit] -= 1
        
        return output
    
    # 对正数排序
    if positives:
        max_val = max(positives)
        exp = 1
        
        digit_num = 1
        while max_val // exp > 0:
            yield arr, [], [], f"处理正数的第 {digit_num} 位（权重 {exp}）"
            
            positives = counting_sort_by_digit(positives, exp)
            yield arr, [], [], f"正数按第 {digit_num} 位排序后: {positives}"
            
            exp *= 10
            digit_num += 1
    
    # 对负数排序（取反后排序，再取反回来并反转）
    if negatives:
        max_val = max(negatives)
        exp = 1
        
        digit_num = 1
        while max_val // exp > 0:
            yield arr, [], [], f"处理负数的第 {digit_num} 位（权重 {exp}）"
            
            negatives = counting_sort_by_digit(negatives, exp)
            yield arr, [], [], f"负数按第 {digit_num} 位排序后: {[-x for x in reversed(negatives)]}"
            
            exp *= 10
            digit_num += 1
        
        # 负数取反回来并反转顺序
        negatives = [-x for x in reversed(negatives)]
    
    # 合并结果
    arr = negatives + positives
    yield arr, [], [], f"合并负数和正数结果"
    yield arr, [], [], f"排序完成！"
