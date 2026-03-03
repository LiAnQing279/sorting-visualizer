"""
数据配置面板
"""
import pygame
from typing import Tuple, Optional


class DataConfigPanel:
    """数据配置面板"""
    
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        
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
        
        # 配置值
        self.data_size = 20        # 采样个数
        self.min_value = 1         # 起点
        self.max_value = 100       # 终点
        self.selected_field = 0    # 当前选中的字段 (0: 采样个数, 1: 起点, 2: 终点)
        
        # 字段名称
        self.field_names = ['采样个数', '起点', '终点']
        
        # 颜色
        self.bg_color = (40, 40, 40)
        self.text_color = (255, 255, 255)
        self.highlight_color = (100, 149, 237)
        self.selected_color = (255, 193, 7)  # 选中字段的颜色
        self.button_color = (70, 130, 180)
        self.button_hover_color = (100, 149, 237)
        
        # 按钮
        self.buttons = []
        self._create_buttons()
    
    def _create_buttons(self):
        """创建按钮"""
        screen_width = self.screen.get_width()
        center_x = screen_width // 2
        
        self.buttons = [
            {
                'rect': pygame.Rect(center_x - 100, 400, 200, 40),
                'text': '确认',
                'action': 'confirm'
            },
            {
                'rect': pygame.Rect(center_x - 100, 460, 200, 40),
                'text': '取消',
                'action': 'cancel'
            }
        ]
    
    def handle_key(self, key: int) -> bool:
        """
        处理按键
        Returns: True if config changed
        """
        changed = False
        
        # 切换选中字段 (Tab 或 上下箭头在字段间切换)
        if key == pygame.K_TAB:
            self.selected_field = (self.selected_field + 1) % 3
        elif key == pygame.K_UP and pygame.key.get_mods() & pygame.KMOD_SHIFT:
            # Shift+Up 切换到上一个字段
            self.selected_field = (self.selected_field - 1) % 3
        elif key == pygame.K_DOWN and pygame.key.get_mods() & pygame.KMOD_SHIFT:
            # Shift+Down 切换到下一个字段
            self.selected_field = (self.selected_field + 1) % 3
        
        # 根据选中字段调整值
        elif key == pygame.K_UP:
            if self.selected_field == 0:  # 采样个数
                self.data_size = min(200, self.data_size + 5)
            elif self.selected_field == 1:  # 起点
                self.min_value = min(self.max_value - 1, self.min_value + 1)
            elif self.selected_field == 2:  # 终点
                self.max_value = min(1000, self.max_value + 10)
            changed = True
        elif key == pygame.K_DOWN:
            if self.selected_field == 0:  # 采样个数
                self.data_size = max(5, self.data_size - 5)
            elif self.selected_field == 1:  # 起点
                self.min_value = max(1, self.min_value - 1)
            elif self.selected_field == 2:  # 终点
                self.max_value = max(self.min_value + 1, self.max_value - 10)
            changed = True
        
        # 快捷键 (保持兼容旧操作)
        elif key == pygame.K_m:
            self.min_value = min(self.max_value - 1, self.min_value + 1)
            changed = True
        elif key == pygame.K_n:
            self.min_value = max(1, self.min_value - 1)
            changed = True
        elif key == pygame.K_x:
            self.max_value = min(1000, self.max_value + 10)
            changed = True
        elif key == pygame.K_y:
            self.max_value = max(self.min_value + 1, self.max_value - 10)
            changed = True
        
        # 数字键快速设置采样个数
        elif pygame.K_0 <= key <= pygame.K_9:
            digit = key - pygame.K_0
            current = self.data_size
            new_size = current * 10 + digit
            if new_size <= 200:
                self.data_size = new_size
                changed = True
        
        return changed
    
    def handle_click(self, pos: Tuple[int, int]) -> Optional[str]:
        """
        处理鼠标点击
        Returns: 'confirm', 'cancel', or None
        """
        for button in self.buttons:
            if button['rect'].collidepoint(pos):
                return button['action']
        return None
    
    def get_config(self) -> dict:
        """获取配置"""
        return {
            'data_size': self.data_size,
            'min_value': self.min_value,
            'max_value': self.max_value,
        }
    
    def set_config(self, config: dict):
        """设置配置"""
        self.data_size = config.get('data_size', 20)
        self.min_value = config.get('min_value', 1)
        self.max_value = config.get('max_value', 100)
    
    def draw(self):
        """绘制配置面板"""
        screen_width = self.screen.get_width()
        screen_height = self.screen.get_height()
        center_x = screen_width // 2
        
        # 背景
        self.screen.fill(self.bg_color)
        
        # 标题
        title = self.title_font.render('数据配置', True, self.text_color)
        title_rect = title.get_rect(center=(center_x, 60))
        self.screen.blit(title, title_rect)
        
        # 说明文字
        help_text = self.small_font.render('使用 ↑↓ 调整值，Tab 切换字段', True, (150, 150, 150))
        help_rect = help_text.get_rect(center=(center_x, 100))
        self.screen.blit(help_text, help_rect)
        # 配置字段
        fields = [
            ('采样个数', self.data_size, '个'),
            ('起点', self.min_value, ''),
            ('终点', self.max_value, ''),
        ]
        
        y_start = 160
        for i, (name, value, unit) in enumerate(fields):
            y = y_start + i * 70
            is_selected = (i == self.selected_field)
            
            # 字段名称
            name_color = self.selected_color if is_selected else self.text_color
            name_text = self.font.render(name, True, name_color)
            name_rect = name_text.get_rect(center=(center_x - 120, y))
            self.screen.blit(name_text, name_rect)
            
            # 值显示框
            value_rect = pygame.Rect(center_x - 50, y - 20, 150, 40)
            border_color = self.selected_color if is_selected else (100, 100, 100)
            pygame.draw.rect(self.screen, border_color, value_rect, 2)
            
            # 值文本
            value_text = self.font.render(f'{value} {unit}', True, self.text_color)
            value_text_rect = value_text.get_rect(center=value_rect.center)
            self.screen.blit(value_text, value_text_rect)
            
            # 调整按钮 (- 和 +)
            minus_rect = pygame.Rect(center_x + 110, y - 15, 30, 30)
            plus_rect = pygame.Rect(center_x + 150, y - 15, 30, 30)
            
            pygame.draw.rect(self.screen, self.button_color, minus_rect, border_radius=5)
            pygame.draw.rect(self.screen, self.button_color, plus_rect, border_radius=5)
            
            minus_text = self.font.render('-', True, self.text_color)
            plus_text = self.font.render('+', True, self.text_color)
            self.screen.blit(minus_text, minus_text.get_rect(center=minus_rect.center))
            self.screen.blit(plus_text, plus_text.get_rect(plus_rect_rect.center))
        
        # 预览：显示生成的数据范围
        preview_text = self.small_font.render(
            f'将生成 {self.data_size} 个范围在 [{self.min_value}, {self.max_value}] 的随机整数',
            True, (150, 150, 150)
        )
        preview_rect = preview_text.get_rect(center=(center_x, 380))
        self.screen.blit(preview_text, preview_rect)
        
        # 按钮
        mouse_pos = pygame.mouse.get_pos()
        for button in self.buttons:
            is_hover = button['rect'].collidepoint(mouse_pos)
            color = self.button_hover_color if is_hover else self.button_color
            pygame.draw.rect(self.screen, color, button['rect'], border_radius=5)
            
            btn_text = self.font.render(button['text'], True, self.text_color)
            btn_text_rect = btn_text.get_rect(center=button['rect'].center)
            self.screen.blit(btn_text, btn_text_rect)
        
        # 快捷键说明
        shortcuts = [
            '快捷键:',
            'Tab - 切换字段',
            '↑/↓ - 调整当前字段值',
            'M/N - 调整起点',
            'X/Y - 调整终点',
        ]
        for i, text in enumerate(shortcuts):
            shortcut_text = self.small_font.render(text, True, (100, 100, 100))
            self.screen.blit(shortcut_text, (20, screen_height - 130 + i * 22))
