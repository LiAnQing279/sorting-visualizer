# 排序算法可视化演示

一个基于 Python Pygame 的排序算法动画演示工具，支持 10 种经典排序算法的可视化学习。

## 功能特性

- **10 种排序算法**：冒泡排序、选择排序、插入排序、快速排序、归并排序、堆排序、希尔排序、计数排序、基数排序、桶排序
- **动画演示**：实时展示排序过程，直观理解算法原理
- **步骤解释**：每一步操作都有详细的中文解释
- **控制功能**：暂停/继续、单步执行、速度调节
- **性能对比**：显示比较次数、交换次数和耗时
- **算法信息**：时间复杂度、空间复杂度、稳定性

## 安装

```bash
pip install -r requirements.txt
```

## 运行

```bash
cd sorting_visualizer
python main.py
```

或

```bash
python -m sorting_visualizer.main
```

## 操作说明

### 主菜单
- 点击"选择排序算法"选择要演示的算法
- 点击"数据配置"调整数据量和数值范围
- 点击"性能对比"查看不同算法的性能比较
- 点击"开始演示"开始排序动画

### 排序演示界面
| 按键 | 功能 |
|------|------|
| 空格 | 暂停/继续 |
| S | 单步执行 |
| ↑ | 加快速度 |
| ↓ | 降低速度 |
| R | 重新开始 |
| ESC | 返回菜单 |

### 颜色说明
- **蓝色**：普通柱子
- **黄色**：正在比较的元素
- **红色**：正在交换的元素
- **绿色**：已排序的元素

## 项目结构

```
sorting_visualizer/
├── __init__.py
├── main.py              # 主程序入口
├── algorithms/          # 排序算法实现
│   ├── __init__.py
│   ├── bubble_sort.py
│   ├── selection_sort.py
│   ├── insertion_sort.py
│   ├── quick_sort.py
│   ├── merge_sort.py
│   ├── heap_sort.py
│   ├── shell_sort.py
│   ├── counting_sort.py
│   ├── radix_sort.py
│   └── bucket_sort.py
├── core/                # 核心可视化模块
│   ├── __init__.py
│   ├── visualizer.py    # 可视化引擎
│   └── animation_controller.py
├── ui/                  # 用户界面
│   ├── __init__.py
│   ├── main_menu.py
│   ├── data_config.py
│   └── performance_panel.py
└── utils/               # 工具函数
    ├── __init__.py
    └── data_generator.py
```

## 算法复杂度对比

| 算法 | 时间复杂度 | 空间复杂度 | 稳定性 |
|------|-----------|-----------|--------|
| 冒泡排序 | O(n²) | O(1) | 稳定 |
| 选择排序 | O(n²) | O(1) | 不稳定 |
| 插入排序 | O(n²) | O(1) | 稳定 |
| 快速排序 | O(n log n) | O(log n) | 不稳定 |
| 归并排序 | O(n log n) | O(n) | 稳定 |
| 堆排序 | O(n log n) | O(1) | 不稳定 |
| 希尔排序 | O(n log n) ~ O(n²) | O(1) | 不稳定 |
| 计数排序 | O(n + k) | O(k) | 稳定 |
| 基数排序 | O(d(n + k)) | O(n + k) | 稳定 |
| 桶排序 | O(n + k) | O(n + k) | 稳定 |

## 扩展

可以轻松添加新的排序算法：

1. 在 `algorithms/` 目录下创建新文件
2. 实现生成器函数，每次 yield 返回 `(arr, comparing, swapped, explanation)`
3. 在 `algorithms/__init__.py` 中导入并添加到 `__all__` 和 `ALGORITHM_INFO`

## 许可证

MIT License
