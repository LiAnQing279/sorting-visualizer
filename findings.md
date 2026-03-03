# 发现与决策

## 需求
- Pygame 图形界面（非 Web）
- 10 种排序算法：冒泡、选择、插入、快速、归并、堆、希尔、计数、基数、桶排序
- 步骤解释功能：每步操作都有详细中文说明
- 控制功能：暂停/继续、单步执行、速度调节
- 性能对比：显示比较次数、交换次数、耗时

## 研究发现
- Pygame 支持中文字体（需使用系统字体如 pingfang）
- Python 生成器非常适合实现逐步排序的可视化
- 柱状图可视化是最直观的排序演示方式
- 颜色编码：蓝色(普通)、黄色(比较)、红色(交换)、绿色(已排序)

## 技术决策
| Decision | Rationale |
|----------|-----------|
| 生成器模式实现排序算法 | 每次 yield 返回 (arr, comparing, swapped, explanation)，便于动画逐帧渲染 |
| Pygame 作为 GUI 框架 | 简单直观，适合柱状图动画，无需 Web 技术 |
| 模块化架构 | algorithms/ (算法) + core/ (可视化) + ui/ (界面) + utils/ (工具) |
| SortState 枚举管理状态 | IDLE/RUNNING/PAUSED/STEP/COMPLETED 清晰定义排序状态 |
| AnimationController 控制播放 | 统一管理暂停、单步、速度调节 |
| 主菜单类 MainMenu | 使用状态机管理菜单状态 (MAIN/ALGORITHM_SELECT/DATA_CONFIG/PERFORMANCE) |

## 遇到的问题
| Issue | Resolution |
|-------|------------|
| python 命令不存在 | 使用 python3 命令 |
| pygame 未安装 | 需要用户 pip install pygame |

## 资源
- 项目目录: /Users/lianqing.7/Documents/Codemaps/do-skills/sorting_visualizer/
- 主入口: sorting_visualizer/main.py
- 算法模块: sorting_visualizer/algorithms/
- 可视化引擎: sorting_visualizer/core/visualizer.py
- 依赖: pygame>=2.5.0

## 视觉/浏览器发现
- 柱状图颜色方案：矩形蓝(100,149,237)、黄色(255,193,7)、红色(220,53,69)、绿色(40,167,69)
- 深色背景(33,37,41)对比度更好
- 控制按钮需要悬停效果提升用户体验
