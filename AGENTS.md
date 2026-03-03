# AGENTS.md - 排序算法可视化项目指南

本文档为 AI 编程代理提供项目开发指南，包含构建命令、代码风格和最佳实践。

## 项目概述

基于 Python + Pygame 的排序算法可视化演示工具，支持 10 种经典排序算法的动画演示。

---

## 构建与运行命令

### 环境配置
```bash
# 安装依赖
pip install -r requirements.txt

# 依赖版本
pygame>=2.5.0
```

### 运行项目
```bash
# 方式 1: 直接运行主程序
cd sorting_visualizer
python main.py

# 方式 2: 作为模块运行
python -m sorting_visualizer.main

# 注意: macOS/Linux 使用 python3 而非 python
python3 main.py
```

### 测试命令
```bash
# 本项目暂无自动化测试框架
# 手动测试：运行 main.py 并测试各功能
```

---

## 项目结构

```
sorting_visualizer/
├── main.py                    # 主入口，包含 SortingVisualizerApp 类
├── algorithms/                # 排序算法模块
│   ├── __init__.py           # 导出所有算法 + ALGORITHM_INFO 元数据
│   ├── bubble_sort.py        # 各算法实现
│   ├── selection_sort.py
│   ├── insertion_sort.py
│   ├── quick_sort.py
│   ├── merge_sort.py
│   ├── heap_sort.py
│   ├── shell_sort.py
│   ├── counting_sort.py
│   ├── radix_sort.py
│   └── bucket_sort.py
├── core/                      # 核心可视化引擎
│   ├── __init__.py
│   ├── visualizer.py         # 可视化渲染引擎
│   └── animation_controller.py  # 动画状态控制
├── ui/                        # 用户界面组件
│   ├── __init__.py
│   ├── main_menu.py          # 主菜单
│   ├── data_config.py        # 数据配置面板
│   └── performance_panel.py  # 性能对比面板
└── utils/                     # 工具函数
    ├── __init__.py
    └── data_generator.py     # 数据生成器
```

---

## 代码风格指南

### 1. 导入组织

**标准顺序**：标准库 → 第三方库 → 本地模块，每组之间空一行。

```python
# 标准库
import os
import random
import sys
from typing import List, Optional, Tuple, Generator
from dataclasses import dataclass
from enum import Enum

# 第三方库
import pygame

# 本地模块
from sorting_visualizer.algorithms import bubble_sort, ALGORITHM_INFO
from sorting_visualizer.core import Visualizer, SortState
from sorting_visualizer.utils import generate_random_data
```

### 2. 类型提示

**强制要求**：所有公共函数和方法必须使用类型提示。

```python
# 函数参数和返回值
def calculate_bar_dimensions(self, arr: List[int]) -> Tuple[int, int, int]:
    ...

# 可选参数
def draw_bars(self, arr: List[int], comparing: List[int], 
              sorted_indices: Optional[List[int]] = None):
    ...

# 复杂泛型
def bubble_sort(arr: List[int]) -> Generator[
    Tuple[List[int], List[int], List[int], str], None, None
]:
    ...

# 实例变量类型提示
self.current_data: List[int] = []
self.generator: Optional[Generator] = None
```

### 3. 文档字符串

**使用中文文档字符串**，采用 Google 风格。

```python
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

def bubble_sort(arr: List[int]) -> Generator[...]:
    """
    冒泡排序生成器
    
    Yields:
        Tuple[List[int], List[int], List[int], str]:
            - arr: 当前数组状态
            - comparing: 正在比较的元素索引
            - swapped: 刚交换的元素索引
            - explanation: 步骤解释
    """
```

### 4. 命名约定

```python
# 类名：PascalCase
class SortingVisualizerApp:
class AnimationController:
class SortState(Enum):

# 函数名：snake_case
def bubble_sort(arr: List[int]):
def generate_random_data(size: int):
def calculate_bar_dimensions(self, arr: List[int]):

# 常量：UPPER_SNAKE_CASE（项目当前使用 CamelCase，建议改为 UPPER_SNAKE_CASE）
ALGORITHM_INFO = {...}  # 当前风格
ALGORITHM_FUNCTIONS = {...}  # 当前风格
# 建议：ALGORITHM_INFO → ALGORITHM_INFO (保持)
# 建议：ALGORITHM_FUNCTIONS → ALGORITHM_FUNCTIONS (保持)

# 私有方法：前导下划线
def _create_buttons(self):
def _draw_main_menu(self):
def _draw_algorithm_select(self):

# 变量名：snake_case
self.current_arr = []
self.step_interval = 0.1
```

### 5. 错误处理

```python
# 捕获特定异常
try:
    arr, comparing, swapped, explanation = next(self.generator)
    # 处理逻辑
    return True
except StopIteration:
    # 生成器耗尽时的清理逻辑
    self.state = SortState.COMPLETED
    return False

# 可选操作使用 try/except
for font_name in chinese_fonts:
    try:
        test_font = pygame.font.SysFont(font_name, 24)
        # 测试字体是否支持中文
        if test_surface.get_width() > 10:
            font_loaded = True
            break
    except:
        continue  # 忽略不可用字体

# 避免：空 except 块
# 错误示例
try:
    ...
except:  # 应指定异常类型
    pass
```

---

## Pygame 开发规范

### 1. 游戏循环结构

```python
def run(self):
    """主循环"""
    while self.running:
        self.handle_events()  # 事件处理
        self.update()          # 状态更新
        self.render()          # 渲染画面

def handle_events(self):
    """事件处理"""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            self.running = False
        elif event.type == pygame.KEYDOWN:
            # 键盘事件处理
            pass
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # 鼠标事件处理
            pass
```

### 2. 渲染模式

```python
def render(self):
    """渲染"""
    # 1. 清空屏幕
    self.screen.fill(self.config.background_color)
    
    # 2. 绘制元素
    self.draw_bars(arr, comparing, swapped)
    self.draw_title(title)
    self.draw_explanation(text)
    
    # 3. 更新显示
    pygame.display.flip()
    
    # 4. 控制帧率
    self.clock.tick(60)  # 60 FPS
```

### 3. 颜色定义

```python
# 使用 RGB 元组定义颜色常量
class VisualConfig:
    bar_color: Tuple[int, int, int] = (100, 149, 237)      # 蓝色
    comparing_color: Tuple[int, int, int] = (255, 193, 7)  # 黄色
    swapped_color: Tuple[int, int, int] = (220, 53, 69)    # 红色
    sorted_color: Tuple[int, int, int] = (40, 167, 69)     # 绿色
    background_color: Tuple[int, int, int] = (33, 37, 41)  # 深灰
    text_color: Tuple[int, int, int] = (255, 255, 255)     # 白色
```

### 4. 中文字体支持

```python
# 尝试多个中文字体，确保跨平台兼容
chinese_fonts = ['arialunicode', 'stheitimedium', 'arial unicode ms', 
                 'heiti', 'songti', 'pingfang']
font_loaded = False

for font_name in chinese_fonts:
    try:
        test_font = pygame.font.SysFont(font_name, 24)
        test_surface = test_font.render('测试', True, (255, 255, 255))
        if test_surface.get_width() > 10:
            self.cn_font = pygame.font.SysFont(font_name, 32)
            font_loaded = True
            break
    except:
        continue

if not font_loaded:
    # 回退到默认字体
    self.cn_font = pygame.font.Font(None, 32)
```

---

## 架构模式

### 1. 生成器模式（核心）

所有排序算法必须是生成器函数，每一步 yield 状态元组：

```python
def bubble_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """
    Yields:
        (arr, comparing, swapped, explanation)
        - arr: 当前数组状态
        - comparing: 正在比较的元素索引列表
        - swapped: 刚交换的元素索引列表
        - explanation: 步骤解释（中文）
    """
    arr = arr.copy()  # 不修改原数组
    
    yield arr, [], [], f"开始冒泡排序，数组长度: {len(arr)}"
    
    # 排序逻辑
    for i in range(n):
        for j in range(0, n - i - 1):
            yield arr, [j, j + 1], [], f"比较 arr[{j}] 和 arr[{j+1}]"
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                yield arr, [], [j, j + 1], f"交换元素"
    
    yield arr, [], [], "排序完成！"
```

### 2. 添加新算法

**步骤**：

1. 在 `algorithms/` 创建新文件，实现生成器函数
2. 在 `algorithms/__init__.py` 中：
   - 添加 import 语句
   - 添加到 `__all__` 列表
   - 添加到 `ALGORITHM_INFO` 字典

```python
# algorithms/new_sort.py
from typing import Generator, List, Tuple

def new_sort(arr: List[int]) -> Generator[Tuple[List[int], List[int], List[int], str], None, None]:
    """新排序算法"""
    arr = arr.copy()
    yield arr, [], [], "开始排序"
    # 实现排序逻辑
    yield arr, [], [], "排序完成"

# algorithms/__init__.py
from .new_sort import new_sort

__all__ = [
    "bubble_sort",
    # ...
    "new_sort",
]

ALGORITHM_INFO = {
    # ...
    "new_sort": {
        "name": "新排序",
        "name_en": "New Sort",
        "time_complexity": "O(n log n)",
        "space_complexity": "O(1)",
        "stable": True,
        "description": "算法描述",
    },
}
```

### 3. 状态机模式

使用 `Enum` 定义状态：

```python
class SortState(Enum):
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    STEP = "step"
    COMPLETED = "completed"
```

---

## 扩展开发

### 添加新 UI 面板

1. 在 `ui/` 创建新模块
2. 在 `ui/__init__.py` 导出
3. 在 `main.py` 中集成

### 性能优化建议

- 使用 `pygame.display.flip()` 而非 `pygame.display.update()`（全屏刷新更高效）
- 限制帧率到 60 FPS：`clock.tick(60)`
- 避免在循环中创建新对象，复用现有实例

---

## 关键文件速查

| 文件 | 用途 | 修改场景 |
|------|------|----------|
| `main.py` | 主程序入口、事件循环 | 添加新功能、修改主循环逻辑 |
| `algorithms/*.py` | 排序算法实现 | 添加/修改排序算法 |
| `algorithms/__init__.py` | 算法元数据注册 | 添加新算法后必须更新 |
| `core/visualizer.py` | 渲染引擎 | 修改视觉效果、颜色方案 |
| `core/animation_controller.py` | 动画状态控制 | 修改动画行为、速度控制 |
| `ui/main_menu.py` | 主菜单界面 | 添加菜单选项、修改 UI |
| `utils/data_generator.py` | 数据生成工具 | 添加新数据生成模式 |

---

## 注意事项

1. **中文字体兼容性**：必须在多个字体中回退测试，确保跨平台显示
2. **生成器模式**：所有算法必须 `yield` 状态元组，不能直接返回
3. **不修改原数组**：算法内部使用 `arr.copy()` 避免副作用
4. **颜色编码**：蓝色(普通)、黄色(比较)、红色(交换)、绿色(已排序)
5. **类型提示**：所有公共 API 必须有完整类型提示
