"""
排序算法可视化演示
主程序入口
"""

import sys
import os
import random
from typing import List, Optional

import pygame

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sorting_visualizer.algorithms import (
    bubble_sort, selection_sort, insertion_sort, quick_sort, merge_sort,
    heap_sort, shell_sort, counting_sort, radix_sort, bucket_sort,
    ALGORITHM_INFO
)
from sorting_visualizer.core import Visualizer, SortState, AnimationController
from sorting_visualizer.ui import MainMenu, PerformancePanel
from sorting_visualizer.utils import generate_random_data


class SortingVisualizerApp:
    """排序可视化应用"""
    
    ALGORITHM_FUNCTIONS = {
        'bubble_sort': bubble_sort,
        'selection_sort': selection_sort,
        'insertion_sort': insertion_sort,
        'quick_sort': quick_sort,
        'merge_sort': merge_sort,
        'heap_sort': heap_sort,
        'shell_sort': shell_sort,
        'counting_sort': counting_sort,
        'radix_sort': radix_sort,
        'bucket_sort': bucket_sort,
    }
    
    def __init__(self, width: int = 1200, height: int = 700):
        pygame.init()
        self.width = width
        self.height = height
        
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("排序算法可视化演示")
        
        self.visualizer = Visualizer(width, height)
        self.menu = MainMenu(self.screen, ALGORITHM_INFO)
        self.performance_panel = PerformancePanel(self.screen)
        
        self.controller = AnimationController(self.visualizer)
        
        self.running = True
        self.in_menu = True
        self.in_performance = False
        self.current_data: List[int] = []
        
        # 帧控制
        self.last_step_time = 0
        self.step_interval = 0.1  # 默认步进间隔（秒）
    
    def generate_data(self) -> List[int]:
        """生成测试数据"""
        config = self.menu.get_config()
        return generate_random_data(
            size=config['data_size'],
            min_val=config['min_value'],
            max_val=config['max_value']
        )
    
    def start_sorting(self):
        """开始排序演示"""
        config = self.menu.get_config()
        algorithm_key = config.get('algorithm')
        
        if not algorithm_key:
            return
        
        # 生成数据
        self.current_data = self.generate_data()
        
        # 获取排序生成器
        sort_func = self.ALGORITHM_FUNCTIONS[algorithm_key]
        generator = sort_func(self.current_data.copy())
        
        # 加载到控制器
        self.controller.load_sort_generator(generator, self.current_data)
        self.controller.play()
        
        self.in_menu = False
        self.in_performance = False
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return
            
            if self.in_menu:
                result = self.menu.handle_event(event)
                if result == "start":
                    self.start_sorting()
                elif result == "quit":
                    self.running = False
            
            elif self.in_performance:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.in_performance = False
                        self.in_menu = True
                    elif event.key == pygame.K_r:
                        self.performance_panel.clear_results()
            
            else:
                # 排序演示中
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.controller.toggle_pause()
                    elif event.key == pygame.K_s:
                        self.controller.step_mode()
                        self.controller.step()
                    elif event.key == pygame.K_UP:
                        self.controller.increase_speed()
                        self.step_interval = 0.1 / self.controller.speed
                    elif event.key == pygame.K_DOWN:
                        self.controller.decrease_speed()
                        self.step_interval = 0.1 / self.controller.speed
                    elif event.key == pygame.K_r:
                        # 重新开始
                        self.start_sorting()
                    elif event.key == pygame.K_ESCAPE:
                        self.in_menu = True
    
    def update(self):
        """更新状态"""
        if self.in_menu or self.in_performance:
            return
        
        # 运行状态下的自动步进
        if self.controller.state == SortState.RUNNING:
            current_time = pygame.time.get_ticks() / 1000.0
            if current_time - self.last_step_time >= self.step_interval:
                self.controller.step()
                self.last_step_time = current_time
        
        # 完成后记录性能
        if self.controller.state == SortState.COMPLETED:
            # 可以在这里记录性能数据
            pass
    
    def render(self):
        """渲染"""
        if self.in_menu:
            self.menu.draw()
        elif self.in_performance:
            self.performance_panel.draw()
        else:
            config = self.menu.get_config()
            algorithm_key = config.get('algorithm', '')
            algo_info = ALGORITHM_INFO.get(algorithm_key, {})
            
            self.controller.render(
                algorithm_name=algo_info.get('name', algorithm_key),
                algorithm_info=algo_info
            )
    
    def run(self):
        """主循环"""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
        
        self.visualizer.close()


def main():
    """主函数"""
    app = SortingVisualizerApp()
    app.run()


if __name__ == "__main__":
    main()
