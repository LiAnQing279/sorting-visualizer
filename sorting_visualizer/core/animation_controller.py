"""
动画控制器
控制排序动画的播放、暂停、单步执行等
"""

from typing import Generator, Tuple, List, Optional
from dataclasses import dataclass, field
from time import time
from enum import Enum

from .visualizer import Visualizer, SortState


@dataclass
class AnimationStats:
    """动画统计信息"""
    comparisons: int = 0
    swaps: int = 0
    start_time: float = 0.0
    elapsed: float = 0.0


class AnimationController:
    """动画控制器"""
    
    def __init__(self, visualizer: Visualizer):
        self.visualizer = visualizer
        self.state = SortState.IDLE
        self.speed = 1.0
        self.generator: Optional[Generator] = None
        self.stats = AnimationStats()
        self.sorted_indices: List[int] = []
        
        # 当前步骤数据
        self.current_arr: List[int] = []
        self.current_comparing: List[int] = []
        self.current_swapped: List[int] = []
        self.current_explanation: str = ""
        
    def load_sort_generator(self, generator: Generator, initial_arr: List[int]):
        """加载排序生成器"""
        self.generator = generator
        self.current_arr = initial_arr.copy()
        self.current_comparing = []
        self.current_swapped = []
        self.current_explanation = "准备开始排序..."
        self.sorted_indices = []
        self.stats = AnimationStats()
        self.state = SortState.IDLE
        
    def step(self) -> bool:
        """
        执行一步排序
        Returns: True if sorting continues, False if completed
        """
        if self.generator is None:
            return False
        
        if self.state == SortState.COMPLETED:
            return False
        
        try:
            arr, comparing, swapped, explanation = next(self.generator)
            self.current_arr = arr
            self.current_comparing = comparing
            self.current_swapped = swapped
            self.current_explanation = explanation
            
            # 更新统计
            if comparing:
                self.stats.comparisons += len(comparing) // 2
            if swapped:
                self.stats.swaps += 1
            
            return True
            
        except StopIteration:
            self.state = SortState.COMPLETED
            self.sorted_indices = list(range(len(self.current_arr)))
            self.current_comparing = []
            self.current_swapped = []
            self.current_explanation = "排序完成！"
            return False
    
    def play(self):
        """开始/继续播放"""
        if self.state == SortState.IDLE:
            self.stats.start_time = time()
            self.state = SortState.RUNNING
        elif self.state == SortState.PAUSED:
            self.state = SortState.RUNNING
    
    def pause(self):
        """暂停"""
        if self.state == SortState.RUNNING:
            self.state = SortState.PAUSED
    
    def toggle_pause(self):
        """切换暂停状态"""
        if self.state == SortState.RUNNING:
            self.pause()
        elif self.state == SortState.PAUSED:
            self.play()
    
    def step_mode(self):
        """进入单步模式"""
        if self.state != SortState.COMPLETED:
            self.state = SortState.STEP
    
    def increase_speed(self):
        """增加速度"""
        self.speed = min(10.0, self.speed + 0.5)
    
    def decrease_speed(self):
        """降低速度"""
        self.speed = max(0.1, self.speed - 0.5)
    
    def reset(self):
        """重置动画"""
        self.state = SortState.IDLE
        self.stats = AnimationStats()
        self.sorted_indices = []
        self.current_comparing = []
        self.current_swapped = []
    
    def update_elapsed_time(self):
        """更新已用时间"""
        if self.stats.start_time > 0:
            self.stats.elapsed = time() - self.stats.start_time
    
    def render(self, algorithm_name: str, algorithm_info: dict):
        """渲染当前帧"""
        self.update_elapsed_time()
        
        self.visualizer.draw_bars(
            self.current_arr,
            self.current_comparing,
            self.current_swapped,
            self.sorted_indices
        )
        self.visualizer.draw_title(algorithm_name)
        self.visualizer.draw_explanation(self.current_explanation)
        self.visualizer.draw_stats(
            self.stats.comparisons,
            self.stats.swaps,
            self.stats.elapsed
        )
        self.visualizer.draw_controls(self.state, self.speed)
        self.visualizer.draw_algorithm_info(algorithm_info)
        self.visualizer.update()
