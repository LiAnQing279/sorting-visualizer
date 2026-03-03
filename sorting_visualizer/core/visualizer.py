"""
可视化引擎
负责将排序过程渲染为动画
"""

import pygame
from typing import List, Tuple, Optional
from dataclasses import dataclass
from enum import Enum
import time


class SortState(Enum):
    """排序状态"""
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    STEP = "step"
    COMPLETED = "completed"


@dataclass
class VisualConfig:
    """可视化配置"""
    bar_width: int = 40
    bar_gap: int = 2
    bar_color: Tuple[int, int, int] = (100, 149, 237)  # 矩形蓝
    comparing_color: Tuple[int, int, int] = (255, 193, 7)  # 比较中：黄色
    swapped_color: Tuple[int, int, int] = (220, 53, 69)  # 交换中：红色
    sorted_color: Tuple[int, int, int] = (40, 167, 69)  # 已排序：绿色
    background_color: Tuple[int, int, int] = (33, 37, 41)  # 深灰背景
    text_color: Tuple[int, int, int] = (255, 255, 255)  # 白色文字
    
    @property
    def bar_total_width(self) -> int:
        return self.bar_width + self.bar_gap


class Visualizer:
    """排序可视化器"""
    
    def __init__(self, width: int = 1200, height: int = 700, config: Optional[VisualConfig] = None):
        pygame.init()
        self.width = width
        self.height = height
        self.config = config or VisualConfig()
        
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("排序算法可视化演示")
        
        # 字体
        self.title_font = pygame.font.Font(None, 36)
        self.text_font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 20)
        
        # 中文字体支持 - 尝试多个可用字体
        chinese_fonts = ['arialunicode', 'stheitimedium', 'arial unicode ms', 'heiti', 'songti', 'pingfang']
        font_loaded = False
        
        for font_name in chinese_fonts:
            try:
                test_font = pygame.font.SysFont(font_name, 24)
                test_surface = test_font.render('测试', True, (255, 255, 255))
                if test_surface.get_width() > 10:
                    self.cn_font_large = pygame.font.SysFont(font_name, 32)
                    self.cn_font_medium = pygame.font.SysFont(font_name, 24)
                    self.cn_font_small = pygame.font.SysFont(font_name, 18)
                    font_loaded = True
                    break
            except:
                continue
        
        if not font_loaded:
            self.cn_font_large = self.title_font
            self.cn_font_medium = self.text_font
            self.cn_font_small = self.small_font
        
        self.clock = pygame.time.Clock()
        
    def calculate_bar_dimensions(self, arr: List[int]) -> Tuple[int, int, int]:
        """
        计算柱状图的尺寸
        Returns: (bar_width, start_x, max_height)
        """
        n = len(arr)
        available_width = self.width - 100  # 左右边距
        bar_width = min(self.config.bar_width, (available_width - (n - 1) * self.config.bar_gap) // n)
        total_width = n * bar_width + (n - 1) * self.config.bar_gap
        start_x = (self.width - total_width) // 2
        max_height = self.height - 250  # 顶部和底部留空
        
        return bar_width, start_x, max_height
    
    def draw_bars(self, arr: List[int], comparing: List[int], swapped: List[int], 
                  sorted_indices: Optional[List[int]] = None):
        """绘制柱状图"""
        self.screen.fill(self.config.background_color)
        
        if not arr:
            return
        
        bar_width, start_x, max_height = self.calculate_bar_dimensions(arr)
        max_val = max(arr) if arr else 1
        
        sorted_indices = sorted_indices or []
        
        for i, val in enumerate(arr):
            # 计算柱子位置和高度
            x = start_x + i * (bar_width + self.config.bar_gap)
            height = int((val / max_val) * max_height)
            y = self.height - 150 - height
            
            # 选择颜色
            if i in swapped:
                color = self.config.swapped_color
            elif i in comparing:
                color = self.config.comparing_color
            elif i in sorted_indices:
                color = self.config.sorted_color
            else:
                color = self.config.bar_color
            
            # 绘制柱子
            pygame.draw.rect(self.screen, color, (x, y, bar_width, height))
            
            # 绘制数值（如果柱子够宽）
            if bar_width >= 20:
                val_text = self.small_font.render(str(val), True, self.config.text_color)
                text_x = x + (bar_width - val_text.get_width()) // 2
                self.screen.blit(val_text, (text_x, y - 20))
    
    def draw_title(self, algorithm_name: str):
        """绘制标题"""
        title = self.cn_font_large.render(f"排序算法演示: {algorithm_name}", True, self.config.text_color)
        title_rect = title.get_rect(center=(self.width // 2, 30))
        self.screen.blit(title, title_rect)
    
    def draw_explanation(self, explanation: str):
        """绘制步骤解释"""
        # 背景
        pygame.draw.rect(self.screen, (50, 50, 50), (50, self.height - 120, self.width - 100, 80))
        
        # 文字（自动换行）
        words = explanation
        lines = []
        current_line = ""
        max_chars = 60
        
        for char in words:
            current_line += char
            if len(current_line) >= max_chars:
                lines.append(current_line)
                current_line = ""
        if current_line:
            lines.append(current_line)
        
        y_offset = self.height - 110
        for line in lines[:3]:  # 最多显示3行
            text = self.cn_font_small.render(line, True, (255, 255, 200))
            self.screen.blit(text, (60, y_offset))
            y_offset += 25
    
    def draw_stats(self, comparisons: int, swaps: int, elapsed: float):
        """绘制统计信息"""
        stats_y = 60
        
        # 背景
        pygame.draw.rect(self.screen, (40, 40, 40), (50, stats_y, 250, 80))
        
        # 统计文字
        comp_text = self.cn_font_small.render(f"比较次数: {comparisons}", True, (200, 200, 255))
        self.screen.blit(comp_text, (60, stats_y + 10))
        
        swap_text = self.cn_font_small.render(f"交换次数: {swaps}", True, (200, 255, 200))
        self.screen.blit(swap_text, (60, stats_y + 35))
        
        time_text = self.cn_font_small.render(f"耗时: {elapsed:.2f}s", True, (255, 200, 200))
        self.screen.blit(time_text, (60, stats_y + 60))
    
    def draw_controls(self, state: SortState, speed: float):
        """绘制控制按钮"""
        controls_y = 70
        controls_x = self.width - 300
        
        # 背景
        pygame.draw.rect(self.screen, (40, 40, 40), (controls_x - 10, controls_y - 10, 260, 100))
        
        # 状态显示
        state_text = {
            SortState.IDLE: "就绪",
            SortState.RUNNING: "运行中",
            SortState.PAUSED: "已暂停",
            SortState.STEP: "单步模式",
            SortState.COMPLETED: "已完成"
        }
        status = self.cn_font_small.render(f"状态: {state_text[state]}", True, (255, 255, 100))
        self.screen.blit(status, (controls_x, controls_y))
        
        # 速度显示
        speed_text = self.cn_font_small.render(f"速度: {speed:.1f}x", True, (100, 255, 255))
        self.screen.blit(speed_text, (controls_x, controls_y + 25))
        
        # 控制说明
        controls = [
            "空格: 暂停/继续",
            "S: 单步执行",
            "↑/↓: 调整速度",
            "R: 重新开始"
        ]
        
        for i, ctrl in enumerate(controls):
            ctrl_text = self.cn_font_small.render(ctrl, True, (180, 180, 180))
            self.screen.blit(ctrl_text, (controls_x, controls_y + 50 + i * 18))
    
    def draw_algorithm_info(self, info: dict):
        """绘制算法信息"""
        info_x = 320
        info_y = 60
        
        # 背景
        pygame.draw.rect(self.screen, (40, 40, 40), (info_x - 10, info_y - 10, 350, 80))
        
        # 时间复杂度
        time_text = self.cn_font_small.render(f"时间复杂度: {info.get('time_complexity', 'N/A')}", True, (255, 200, 150))
        self.screen.blit(time_text, (info_x, info_y))
        
        # 空间复杂度
        space_text = self.cn_font_small.render(f"空间复杂度: {info.get('space_complexity', 'N/A')}", True, (150, 255, 200))
        self.screen.blit(space_text, (info_x, info_y + 22))
        
        # 稳定性
        stable = info.get('stable', False)
        stable_text = self.cn_font_small.render(f"稳定性: {'稳定' if stable else '不稳定'}", True, 
                                                 (100, 255, 100) if stable else (255, 100, 100))
        self.screen.blit(stable_text, (info_x, info_y + 44))
    
    def update(self):
        """更新显示"""
        pygame.display.flip()
        self.clock.tick(60)
    
    def close(self):
        """关闭可视化器"""
        pygame.quit()
