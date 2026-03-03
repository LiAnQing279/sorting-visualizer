"""
性能对比面板
"""

import pygame
from typing import Dict, List, Optional
from dataclasses import dataclass
import time


@dataclass
class PerformanceResult:
    """性能测试结果"""
    algorithm: str
    comparisons: int
    swaps: int
    elapsed: float
    data_size: int


class PerformancePanel:
    """性能对比面板"""
    
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.results: List[PerformanceResult] = []
        
        # 字体 - 尝试多个可用中文字体
        chinese_fonts = ['arialunicode', 'stheitimedium', 'arial unicode ms', 'heiti', 'songti', 'pingfang']
        font_loaded = False
        
        for font_name in chinese_fonts:
            try:
                test_font = pygame.font.SysFont(font_name, 24)
                test_surface = test_font.render('测试', True, (255, 255, 255))
                if test_surface.get_width() > 10:
                    self.font = pygame.font.SysFont(font_name, 24)
                    self.small_font = pygame.font.SysFont(font_name, 18)
                    self.title_font = pygame.font.SysFont(font_name, 36)
                    font_loaded = True
                    break
            except:
                continue
        
        if not font_loaded:
            self.font = pygame.font.Font(None, 32)
            self.small_font = pygame.font.Font(None, 24)
            self.title_font = pygame.font.Font(None, 42)
        
        self.bg_color = (33, 37, 41)
        self.text_color = (255, 255, 255)
    
    def add_result(self, result: PerformanceResult):
        """添加测试结果"""
        self.results.append(result)
    
    def clear_results(self):
        """清空结果"""
        self.results = []
    
    def draw(self):
        """绘制性能对比"""
        self.screen.fill(self.bg_color)
        
        # 标题
        title = self.title_font.render("性能对比结果", True, self.text_color)
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 50))
        self.screen.blit(title, title_rect)
        
        if not self.results:
            hint = self.font.render("暂无测试结果", True, (150, 150, 150))
            hint_rect = hint.get_rect(center=(self.screen.get_width() // 2, 200))
            self.screen.blit(hint, hint_rect)
            pygame.display.flip()
            return
        
        # 表头
        headers = ["算法", "数据量", "比较次数", "交换次数", "耗时(秒)"]
        header_y = 100
        col_widths = [150, 80, 100, 100, 100]
        start_x = (self.screen.get_width() - sum(col_widths)) // 2
        
        for i, header in enumerate(headers):
            x = start_x + sum(col_widths[:i])
            text = self.font.render(header, True, (200, 200, 100))
            self.screen.blit(text, (x, header_y))
        
        # 数据行
        for row_idx, result in enumerate(self.results):
            row_y = header_y + 40 + row_idx * 35
            
            # 数据
            data = [
                result.algorithm,
                str(result.data_size),
                str(result.comparisons),
                str(result.swaps),
                f"{result.elapsed:.3f}"
            ]
            
            for col_idx, value in enumerate(data):
                x = start_x + sum(col_widths[:col_idx])
                text = self.small_font.render(value, True, self.text_color)
                self.screen.blit(text, (x, row_y))
        
        pygame.display.flip()
