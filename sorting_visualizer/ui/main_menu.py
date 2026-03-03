"""
主菜单界面
允许用户选择排序算法和配置参数
"""

import pygame
from typing import List, Dict, Callable, Optional, Tuple
from dataclasses import dataclass
from enum import Enum


@dataclass
class Button:
    """按钮"""
    rect: pygame.Rect
    text: str
    color: Tuple[int, int, int]
    hover_color: Tuple[int, int, int]
    callback: Optional[Callable] = None
    
    def is_hovered(self, mouse_pos: Tuple[int, int]) -> bool:
        return self.rect.collidepoint(mouse_pos)
    
    def draw(self, screen: pygame.Surface, font: pygame.font.Font, mouse_pos: Tuple[int, int]):
        color = self.hover_color if self.is_hovered(mouse_pos) else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=8)
        pygame.draw.rect(screen, (200, 200, 200), self.rect, 2, border_radius=8)
        
        text_surface = font.render(self.text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)


class MenuState(Enum):
    """菜单状态"""
    MAIN = "main"
    ALGORITHM_SELECT = "algorithm"
    DATA_CONFIG = "data"
    PERFORMANCE = "performance"


class MainMenu:
    """主菜单"""
    
    def __init__(self, screen: pygame.Surface, algorithms: Dict[str, dict]):
        self.screen = screen
        self.algorithms = algorithms
        self.state = MenuState.MAIN
        
        # 颜色配置
        self.bg_color = (33, 37, 41)
        self.button_color = (70, 130, 180)
        self.hover_color = (100, 149, 237)
        self.selected_color = (40, 167, 69)
        self.text_color = (255, 255, 255)
        
        # 字体 - 尝试多个可用中文字体
        chinese_fonts = ['arialunicode', 'stheitimedium', 'arial unicode ms', 'heiti', 'songti', 'pingfang']
        font_loaded = False
        
        for font_name in chinese_fonts:
            try:
                test_font = pygame.font.SysFont(font_name, 24)
                test_surface = test_font.render('测试', True, (255, 255, 255))
                if test_surface.get_width() > 10:
                    self.title_font = pygame.font.SysFont(font_name, 48)
                    self.button_font = pygame.font.SysFont(font_name, 24)
                    self.small_font = pygame.font.SysFont(font_name, 18)
                    font_loaded = True
                    break
            except:
                continue
        
        if not font_loaded:
            self.title_font = pygame.font.Font(None, 56)
            self.button_font = pygame.font.Font(None, 32)
            self.small_font = pygame.font.Font(None, 24)
        
        # 选中的算法
        self.selected_algorithm: Optional[str] = None
        
        # 数据配置
        self.data_size = 20
        self.min_value = 1
        self.max_value = 100
        
        # 创建按钮
        self._create_buttons()
    
    def _create_buttons(self):
        """创建所有按钮"""
        screen_width = self.screen.get_width()
        screen_height = self.screen.get_height()
        
        # 主菜单按钮
        center_x = screen_width // 2
        self.main_buttons = [
            Button(
                rect=pygame.Rect(center_x - 150, 200, 300, 60),
                text="选择排序算法",
                color=self.button_color,
                hover_color=self.hover_color
            ),
            Button(
                rect=pygame.Rect(center_x - 150, 280, 300, 60),
                text="数据配置",
                color=self.button_color,
                hover_color=self.hover_color
            ),
            Button(
                rect=pygame.Rect(center_x - 150, 360, 300, 60),
                text="性能对比",
                color=self.button_color,
                hover_color=self.hover_color
            ),
            Button(
                rect=pygame.Rect(center_x - 150, 440, 300, 60),
                text="开始演示",
                color=(40, 167, 69),
                hover_color=(60, 200, 90)
            ),
        ]
        
        # 算法选择按钮
        self.algo_buttons = []
        algo_names = list(self.algorithms.keys())
        cols = 2
        rows = (len(algo_names) + cols - 1) // cols
        
        button_width = 200
        button_height = 50
        start_x = center_x - (cols * button_width + (cols - 1) * 20) // 2
        start_y = 150
        
        for i, algo_name in enumerate(algo_names):
            row = i // cols
            col = i % cols
            x = start_x + col * (button_width + 20)
            y = start_y + row * (button_height + 15)
            
            info = self.algorithms[algo_name]
            self.algo_buttons.append({
                'button': Button(
                    rect=pygame.Rect(x, y, button_width, button_height),
                    text=info['name'],
                    color=self.button_color,
                    hover_color=self.hover_color
                ),
                'key': algo_name
            })
        
        # 返回按钮
        self.back_button = Button(
            rect=pygame.Rect(20, screen_height - 60, 100, 40),
            text="返回",
            color=(108, 117, 125),
            hover_color=(150, 150, 150)
        )
    
    def handle_event(self, event: pygame.event.Event) -> Optional[str]:
        """处理事件"""
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            
            if self.state == MenuState.MAIN:
                # 主菜单按钮点击
                for i, button in enumerate(self.main_buttons):
                    if button.is_hovered(mouse_pos):
                        if i == 0:  # 选择算法
                            self.state = MenuState.ALGORITHM_SELECT
                        elif i == 1:  # 数据配置
                            self.state = MenuState.DATA_CONFIG
                        elif i == 2:  # 性能对比
                            self.state = MenuState.PERFORMANCE
                        elif i == 3:  # 开始演示
                            if self.selected_algorithm:
                                return "start"
                            else:
                                print("Please select an algorithm first!")
                                return None
            elif self.state == MenuState.ALGORITHM_SELECT:
                # 返回按钮
                if self.back_button.is_hovered(mouse_pos):
                    self.state = MenuState.MAIN
                    return None
                
                # 算法按钮
                for item in self.algo_buttons:
                    if item['button'].is_hovered(mouse_pos):
                        self.selected_algorithm = item['key']
                        self.state = MenuState.MAIN
                        return None
            
            elif self.state == MenuState.DATA_CONFIG:
                if self.back_button.is_hovered(mouse_pos):
                    self.state = MenuState.MAIN
                    return None
            
            elif self.state == MenuState.PERFORMANCE:
                if self.back_button.is_hovered(mouse_pos):
                    self.state = MenuState.MAIN
                    return None
        
        elif event.type == pygame.KEYDOWN:
            if self.state == MenuState.DATA_CONFIG:
                # 数据配置界面的键盘控制
                if event.key == pygame.K_UP:
                    self.data_size = min(100, self.data_size + 5)
                elif event.key == pygame.K_DOWN:
                    self.data_size = max(5, self.data_size - 5)
                elif event.key == pygame.K_m:
                    self.min_value = max(0, self.min_value - 10)
                elif event.key == pygame.K_n:
                    self.min_value = min(self.max_value - 1, self.min_value + 10)
                elif event.key == pygame.K_x:
                    self.max_value = max(self.min_value + 1, self.max_value - 10)
                elif event.key == pygame.K_y:
                    self.max_value = min(1000, self.max_value + 10)
                elif event.key == pygame.K_ESCAPE:
                    self.state = MenuState.MAIN
            elif event.key == pygame.K_ESCAPE:
                if self.state != MenuState.MAIN:
                    self.state = MenuState.MAIN
                else:
                    return "quit"
        
        return None
    
    def draw(self):
        """绘制菜单"""
        self.screen.fill(self.bg_color)
        
        if self.state == MenuState.MAIN:
            self._draw_main_menu()
        elif self.state == MenuState.ALGORITHM_SELECT:
            self._draw_algorithm_select()
        elif self.state == MenuState.DATA_CONFIG:
            self._draw_data_config()
        elif self.state == MenuState.PERFORMANCE:
            self._draw_performance()
        
        pygame.display.flip()
    
    def _draw_main_menu(self):
        """绘制主菜单"""
        # 标题
        title = self.title_font.render("排序算法可视化演示", True, self.text_color)
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 100))
        self.screen.blit(title, title_rect)
        
        # 选中的算法
        if self.selected_algorithm:
            algo_info = self.algorithms[self.selected_algorithm]
            selected_text = self.small_font.render(
                f"当前选择: {algo_info['name']}", True, (100, 255, 100)
            )
            selected_rect = selected_text.get_rect(center=(self.screen.get_width() // 2, 150))
            self.screen.blit(selected_text, selected_rect)
        else:
            hint_text = self.small_font.render("请先选择排序算法", True, (255, 200, 100))
            hint_rect = hint_text.get_rect(center=(self.screen.get_width() // 2, 150))
            self.screen.blit(hint_text, hint_rect)
        
        # 按钮
        mouse_pos = pygame.mouse.get_pos()
        for button in self.main_buttons:
            button.draw(self.screen, self.button_font, mouse_pos)
    
    def _draw_algorithm_select(self):
        """绘制算法选择界面"""
        # 标题
        title = self.title_font.render("选择排序算法", True, self.text_color)
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 60))
        self.screen.blit(title, title_rect)
        
        # 当前选中
        if self.selected_algorithm:
            algo_info = self.algorithms[self.selected_algorithm]
            # 显示算法信息
            info_y = self.screen.get_height() - 200
            pygame.draw.rect(self.screen, (50, 50, 50), 
                           (100, info_y, self.screen.get_width() - 200, 150))
            
            name_text = self.button_font.render(f"当前: {algo_info['name']}", True, (100, 255, 100))
            self.screen.blit(name_text, (120, info_y + 10))
            
            desc_text = self.small_font.render(algo_info['description'], True, (200, 200, 200))
            self.screen.blit(desc_text, (120, info_y + 45))
            
            time_text = self.small_font.render(f"时间复杂度: {algo_info['time_complexity']}", True, (255, 200, 150))
            self.screen.blit(time_text, (120, info_y + 75))
            
            space_text = self.small_font.render(f"空间复杂度: {algo_info['space_complexity']}", True, (150, 255, 200))
            self.screen.blit(space_text, (120, info_y + 100))
        
        # 按钮
        mouse_pos = pygame.mouse.get_pos()
        for item in self.algo_buttons:
            button = item['button']
            # 选中状态高亮
            if item['key'] == self.selected_algorithm:
                pygame.draw.rect(self.screen, self.selected_color, button.rect, border_radius=8)
                pygame.draw.rect(self.screen, (200, 200, 200), button.rect, 2, border_radius=8)
                text_surface = self.button_font.render(button.text, True, (255, 255, 255))
                text_rect = text_surface.get_rect(center=button.rect.center)
                self.screen.blit(text_surface, text_rect)
            else:
                button.draw(self.screen, self.button_font, mouse_pos)
        
        # 返回按钮
        self.back_button.draw(self.screen, self.small_font, mouse_pos)
    
    def _draw_data_config(self):
        """绘制数据配置界面"""
        # 标题
        title = self.title_font.render("数据配置", True, self.text_color)
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 60))
        self.screen.blit(title, title_rect)
        
        # 配置项
        config_y = 150
        config_items = [
            f"数据量: {self.data_size} (使用 ↑/↓ 调整，范围 5-100)",
            f"最小值: {self.min_value}",
            f"最大值: {self.max_value}",
            "",
            "按键说明:",
            "↑/↓: 增减数据量",
            "M/N: 调整最小值",
            "X/Y: 调整最大值",
        ]
        
        for i, text in enumerate(config_items):
            text_surface = self.button_font.render(text, True, self.text_color)
            self.screen.blit(text_surface, (100, config_y + i * 40))
        
        # 返回按钮
        mouse_pos = pygame.mouse.get_pos()
        self.back_button.draw(self.screen, self.small_font, mouse_pos)
    
    def _draw_performance(self):
        """绘制性能对比界面"""
        # 标题
        title = self.title_font.render("性能对比", True, self.text_color)
        title_rect = title.get_rect(center=(self.screen.get_width() // 2, 60))
        self.screen.blit(title, title_rect)
        
        # 提示
        hint = self.small_font.render("选择多个算法进行性能对比（开发中...）", True, (200, 200, 200))
        hint_rect = hint.get_rect(center=(self.screen.get_width() // 2, 150))
        self.screen.blit(hint, hint_rect)
        
        # 算法列表
        y = 200
        for algo_key, info in self.algorithms.items():
            text = f"{info['name']}: {info['time_complexity']}"
            text_surface = self.small_font.render(text, True, self.text_color)
            self.screen.blit(text_surface, (100, y))
            y += 30
        
        # 返回按钮
        mouse_pos = pygame.mouse.get_pos()
        self.back_button.draw(self.screen, self.small_font, mouse_pos)
    
    def get_config(self) -> dict:
        """获取当前配置"""
        return {
            'algorithm': self.selected_algorithm,
            'data_size': self.data_size,
            'min_value': self.min_value,
            'max_value': self.max_value,
        }
