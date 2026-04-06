# 四子棋游戏设计文档

## 1. 概述

四子棋（Connect Four）是一个双人棋类游戏，玩家轮流在 7 列 6 行的棋盘上落子，先将四子连成一线（横、竖、斜）者获胜。

## 2. 架构设计

### 2.1 包结构

```
source/
├── game/
│   ├── __init__.py
│   ├── board.py           # 棋盘类
│   ├── game.py            # 游戏控制类
│   ├── game_controller.py # 游戏流程控制器
│   └── player.py          # 玩家枚举/常量
└── gui/
    ├── __init__.py
    ├── constants.py       # 常量定义
    ├── cute_button.py     # 可爱按钮组件
    ├── sound_manager.py   # 音效管理器
    ├── animation.py       # 动画管理器
    ├── board_canvas.py    # 棋盘画布组件
    └── main_window.py     # 主窗口界面
```

### 2.2 模块职责

- **game 包**：纯游戏逻辑，不依赖任何 GUI 库
  - `Board`：棋盘状态管理
  - `Game`：游戏核心逻辑（落子、胜负判断）
  - `GameController`：游戏流程控制（动画协调、状态管理）
- **gui 包**：纯界面展示，不处理游戏逻辑
  - 通过调用 `GameController` 接口实现功能
  - 只负责界面渲染和用户交互

## 3. 接口设计

### 3.1 game/player.py

```python
class Player:
    EMPTY = 0   # 空位
    ONE = 1     # 玩家1
    TWO = 2     # 玩家2
```

### 3.2 game/board.py

```python
class Board:
    ROWS = 6
    COLS = 7
    
    def __init__(self):
        # 初始化 6x7 的棋盘，全部为空
        
    def drop_piece(self, col: int, player: int) -> int:
        """
        在指定列落子
        Args:
            col: 列索引 (0-6)
            player: 玩家 (Player.ONE 或 Player.TWO)
        Returns:
            落子的行索引 (0-5)，如果列已满返回 -1
        """
        
    def get_cell(self, row: int, col: int) -> int:
        """获取指定位置的棋子 (0=空, 1=玩家1, 2=玩家2)"""
        
    def is_full(self) -> bool:
        """棋盘是否已满"""
        
    def get_valid_columns(self) -> list[int]:
        """获取可以落子的列列表"""
        
    def check_win(self, row: int, col: int) -> bool:
        """
        检查指定位置是否形成四连
        Args:
            row: 行索引
            col: 列索引
        Returns:
            是否获胜
        """
        
    def reset(self):
        """重置棋盘"""
```

### 3.3 game/game.py

```python
class Game:
    def __init__(self):
        # 初始化棋盘
        # 当前玩家为 Player.ONE
        # 游戏状态：进行中
        
    def drop_piece(self, col: int) -> tuple[bool, int]:
        """
        当前玩家落子
        Args:
            col: 列索引
        Returns:
            (是否成功, 落子的行索引)
        """
        
    def get_current_player(self) -> int:
        """获取当前玩家"""
        
    def switch_player(self):
        """切换玩家"""
        
    def check_win(self, row: int, col: int) -> bool:
        """检查是否获胜"""
        
    def is_draw(self) -> bool:
        """是否平局"""
        
    def is_game_over(self) -> bool:
        """游戏是否结束"""
        
    def get_winner(self) -> int | None:
        """
        获取获胜者
        Returns:
            Player.ONE 或 Player.TWO 表示获胜者，None 表示无获胜者
        """
        
    def get_board(self) -> Board:
        """获取棋盘对象"""
        
    def reset(self):
        """重置游戏"""
```

### 3.4 game/game_controller.py

```python
class GameController:
    """
    游戏流程控制器
    协调游戏逻辑与界面交互，管理动画与游戏状态的同步
    """
    
    def __init__(self):
        # 创建 Game 实例
        # 初始化动画状态
        
    def can_make_move(self) -> bool:
        """
        检查是否可以落子
        Returns: 游戏未结束且未在动画中时返回 True
        """
        
    def validate_move(self, col: int) -> tuple[bool, int]:
        """
        验证落子是否可行（不实际执行）
        Returns: (是否可行, 目标行)
        """
        
    def start_animation(self):
        """标记动画开始"""
        
    def end_animation(self):
        """标记动画结束"""
        
    def is_animating(self) -> bool:
        """检查是否正在动画"""
        
    def execute_move(self, col: int) -> tuple[bool, int, bool]:
        """
        执行落子（动画完成后调用）
        Returns: (是否成功, 落子行, 游戏是否结束)
        """
        
    # 代理方法
    def get_current_player(self) -> int: ...
    def is_game_over(self) -> bool: ...
    def get_winner(self) -> int | None: ...
    def is_draw(self) -> bool: ...
    def reset(self): ...
```

### 3.5 gui/main_window.py

```python
class MainWindow:
    def __init__(self):
        # 初始化 Tkinter 窗口
        # 创建 GameController 实例（而非直接使用 Game）
        # 创建音效、动画、棋盘组件
        
    def create_widgets(self):
        # 创建列按钮（7个，使用 CuteButton）
        # 创建棋盘画布（BoardCanvas）
        # 创建状态标签
        
    def on_column_click(self, col: int):
        # 调用 game_controller.can_make_move() 检查
        # 调用 game_controller.validate_move() 验证
        # 播放音效
        # 调用 animation_manager.animate_drop() 播放动画
        # 动画完成后调用 game_controller.execute_move()
        # 更新界面显示
        
    def update_status(self):
        # 根据 game_controller.get_current_player() 更新状态
        
    def handle_game_over(self):
        # 根据 game_controller.get_winner() 显示结果
        
    def run(self):
        # 启动主循环
```

## 4. 主流程伪代码

### 4.1 游戏主流程

```
初始化游戏:
    创建 Board 实例
    当前玩家 = 玩家1
    游戏结束 = False
    获胜者 = None

游戏循环 (在 GUI 事件驱动):
    等待玩家点击某一列
    
    如果该列已满:
        提示列已满，等待重新选择
        继续循环
    
    在该列落子
    获取落子行号
    
    更新棋盘显示
    
    检查是否获胜:
        如果获胜:
            游戏结束 = True
            获胜者 = 当前玩家
            显示获胜信息
            结束游戏
    
    检查是否平局:
        如果平局:
            游戏结束 = True
            显示平局信息
            结束游戏
    
    切换当前玩家
```

### 4.2 获胜检查算法

```
检查四连(行, 列, 玩家):
    方向列表 = [(0,1), (1,0), (1,1), (1,-1)]  # 横、竖、两对角线
    
    对于每个方向 (dx, dy):
        计数 = 1
        
        # 正向检查
        r = 行 + dx, c = 列 + dy
        当 r,c 在棋盘内 且 棋盘[r][c] == 玩家:
            计数 += 1
            r += dx, c += dy
        
        # 反向检查
        r = 行 - dx, c = 列 - dy
        当 r,c 在棋盘内 且 棋盘[r][c] == 玩家:
            计数 += 1
            r -= dx, c -= dy
        
        如果 计数 >= 4:
            返回 True
    
    返回 False
```

## 5. 主流程测试用例

### 5.1 Board 类测试

| 测试用例 | 输入 | 预期输出 |
|---------|------|---------|
| 初始化棋盘 | 创建 Board | 6x7 全空棋盘 |
| 正常落子 | 在第 0 列落子 | 返回行号 0，该位置为当前玩家 |
| 列堆叠 | 同一列落子两次 | 第一次行 0，第二次行 1 |
| 列满 | 同一列落子 7 次 | 第 7 次返回 -1 |
| 获取可落子列 | 部分列满 | 返回未满列列表 |
| 横向获胜 | 4 个横向连续同色 | check_win 返回 True |
| 纵向获胜 | 4 个纵向连续同色 | check_win 返回 True |
| 对角线获胜 | 4 个对角线连续同色 | check_win 返回 True |
| 反斜对角线获胜 | 4 个反斜对角线连续同色 | check_win 返回 True |
| 未获胜 | 少于 4 个连续 | check_win 返回 False |
| 棋盘满 | 填满所有格子 | is_full 返回 True |

### 5.2 Game 类测试

| 测试用例 | 输入 | 预期输出 |
|---------|------|---------|
| 初始化 | 创建 Game | 玩家1先手，游戏未结束 |
| 正常落子 | drop_piece(3) | 成功，返回行号，切换玩家 |
| 无效落子 | 满列落子 | 失败，玩家不变 |
| 玩家切换 | 落子后 | 玩家1变玩家2，玩家2变玩家1 |
| 获胜检测 | 形成四连 | is_game_over True，get_winner 返回获胜者 |
| 平局检测 | 棋盘满且无获胜 | is_draw True，is_game_over True |

## 6. 界面设计

### 6.1 布局

```
+---------------------------------------+
|  状态栏: "玩家 1 的回合"               |
+---------------------------------------+
|  [1]  [2]  [3]  [4]  [5]  [6]  [7]   |  <- 列按钮
+---------------------------------------+
|  |   |   |   |   |   |   |   |       |
|  |   |   |   |   |   |   |   |  第5行 |
|  |   |   |   |   |   |   |   |       |
|  |   |   |   |   |   |   |   |  第4行 |
|  |   |   |   |   |   |   |   |       |
|  |   |   |   |   |   |   |   |  第3行 |
|  |   |   |   |   |   |   |   |       |
|  |   |   |   |   |   |   |   |  第2行 |
|  |   |   |   |   |   |   |   |       |
|  |   |   |   |   |   |   |   |  第1行 |
|  |   |   |   |   |   |   |   |       |
|  |   |   |   |   |   |   |   |  第0行 |
+---------------------------------------+
```

### 6.2 颜色方案

- 玩家1：红色
- 玩家2：黄色
- 空位：白色/灰色
- 棋盘背景：蓝色

## 7. 文件清单

### 7.1 源代码文件

| 文件路径 | 说明 |
|---------|------|
| source/game/__init__.py | game 包初始化 |
| source/game/player.py | 玩家常量 |
| source/game/board.py | 棋盘逻辑 |
| source/game/game.py | 游戏核心逻辑 |
| source/game/game_controller.py | 游戏流程控制器（新增） |
| source/gui/__init__.py | gui 包初始化 |
| source/gui/constants.py | GUI 常量定义 |
| source/gui/cute_button.py | 可爱按钮组件 |
| source/gui/sound_manager.py | 音效管理器 |
| source/gui/animation.py | 动画管理器 |
| source/gui/board_canvas.py | 棋盘画布组件 |
| source/gui/main_window.py | 主窗口 |

### 7.2 测试文件

| 文件路径 | 说明 |
|---------|------|
| tests/primary/test_board.py | Board 主流程测试 |
| tests/primary/test_game.py | Game 主流程测试 |
| tests/edge/test_board_edge.py | Board 边缘测试 |
| tests/edge/test_game_edge.py | Game 边缘测试 |
