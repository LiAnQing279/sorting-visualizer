"""
数据生成器
生成不同类型的测试数据
"""

import random
from typing import List


def generate_random_data(size: int, min_val: int = 1, max_val: int = 100) -> List[int]:
    """
    生成随机数据
    
    Args:
        size: 数据量
        min_val: 最小值
        max_val: 最大值
    
    Returns:
        随机整数列表
    """
    return [random.randint(min_val, max_val) for _ in range(size)]


def generate_nearly_sorted(size: int, swap_ratio: float = 0.1) -> List[int]:
    """
    生成近乎有序的数据
    
    Args:
        size: 数据量
        swap_ratio: 交换比例
    
    Returns:
        近乎有序的整数列表
    """
    data = list(range(1, size + 1))
    swap_count = int(size * swap_ratio)
    
    for _ in range(swap_count):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        data[i], data[j] = data[j], data[i]
    
    return data


def generate_reversed(size: int) -> List[int]:
    """
    生成逆序数据
    
    Args:
        size: 数据量
    
    Returns:
        逆序整数列表
    """
    return list(range(size, 0, -1))


def generate_few_unique(size: int, unique_count: int = 5) -> List[int]:
    """
    生成少量不同值的数据
    
    Args:
        size: 数据量
        unique_count: 不同值的数量
    
    Returns:
        少量不同值的整数列表
    """
    unique_values = list(range(1, unique_count + 1))
    return [random.choice(unique_values) for _ in range(size)]
