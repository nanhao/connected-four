# GUI 组件拆分重构设计文档

## 1. 概述

将 `main_window.py` 中的代码按组件拆分到多个文件中，提高代码的可维护性和可读性。

## 2. 拆分方案

### 2.1 文件结构

```
source/gui/
├── __init__.py          # 包初始化，导出 MainWindow
├── constants.py         # 常量定义（颜色、emoji、尺寸等）
├── cute_button.py       # 可爱风格按钮组件
├── sound_manager.py     # 音效管理器
├── animation.py         # 动画效果管理
├── board_canvas.py      # 棋盘画布组件
└── main_window.py       # 主窗口（整合各组件）
```

### 2.2 各组件职责

#### constants.py
- 界面尺寸常量（CELL_SIZE, BOARD_PADDING 等）
- 动画常量（ANIMATION_DURATION, ANIMATION_STEPS）
- 颜色常量（粉色主题配色）
- Emoji 常量（🐱, 🐶, ⬜, ⬇️）

#### cute_button.py
- CuteButton 类
- 创建可爱风格的圆角按钮
- 封装按钮样式配置

#### sound_manager.py
- SoundManager 类
- 播放各种音效（启动、落子、获胜、平局、错误）
- 后台线程播放，避免阻塞 GUI

#### animation.py
- AnimationManager 类
- 落子动画效果（从顶部落下 + 弹跳）
- 动画状态管理

#### board_canvas.py
- BoardCanvas 类
- 棋盘画布组件
- 绘制棋盘格子（粉色圆角背景）
- 显示/更新 emoji 棋子
- 获取格子坐标

#### main_window.py
- MainWindow 类（简化版）
- 整合各组件
- 通过 GameController 处理游戏流程
- 协调动画和音效（不处理游戏逻辑）

## 3. 接口设计

### constants.py
```python
# 尺寸常量
CELL_SIZE = 70
BOARD_PADDING = 25
ANIMATION_DURATION = 300
ANIMATION_STEPS = 10

# 颜色常量
COLOR_BG = "#FFE4E1"
COLOR_BOARD = "#FF69B4"
...

# Emoji 常量
EMOJI_PLAYER1 = "🐱"
EMOJI_PLAYER2 = "🐶"
...
```

### cute_button.py
```python
class CuteButton:
    @staticmethod
    def create(parent, text, command, **kwargs) -> tk.Button:
        """创建可爱风格按钮"""
```

### sound_manager.py
```python
class SoundManager:
    def play(self, sound_type: str):
        """播放指定类型的音效"""
```

### animation.py
```python
class AnimationManager:
    def __init__(self, canvas, root):
        self._canvas = canvas
        self._root = root
        self._animating = False
    
    def is_animating(self) -> bool:
        """是否正在播放动画"""
    
    def animate_drop(self, target_row, col, player, cell_size, 
                     board_padding, on_complete):
        """播放落子动画，完成后调用回调函数"""
```

### board_canvas.py
```python
class BoardCanvas:
    def __init__(self, parent, on_column_click):
        """初始化棋盘画布"""
    
    def update_cell(self, row, col, player):
        """更新指定格子的 emoji"""
    
    def get_cell_position(self, row, col) -> tuple[int, int]:
        """获取格子的坐标位置"""
    
    def create_animation_piece(self, col, player) -> int:
        """创建用于动画的临时棋子，返回 canvas id"""
    
    def move_piece(self, piece_id, x, y):
        """移动棋子到指定位置"""
    
    def delete_piece(self, piece_id):
        """删除棋子"""
```

### main_window.py
```python
class MainWindow:
    def __init__(self):
        # 初始化各组件
        self._game_controller = GameController()  # 游戏流程控制器
        self._sound_manager = SoundManager()
        self._animation_manager = AnimationManager(...)
        self._board_canvas = BoardCanvas(...)
        # ...
    
    def _on_column_click(self, col: int):
        # 1. 检查是否可以落子
        if not self._game_controller.can_make_move():
            return
        
        # 2. 验证落子
        valid, test_row = self._game_controller.validate_move(col)
        if not valid:
            # 显示错误提示
            return
        
        # 3. 播放音效和动画
        self._sound_manager.play('drop')
        self._game_controller.start_animation()
        
        # 4. 动画完成后执行落子
        def on_animation_complete():
            self._game_controller.end_animation()
            success, row, game_over = self._game_controller.execute_move(col)
            # 更新界面...
```

## 4. 主流程

```
初始化:
    创建 GameController（管理游戏流程）
    创建 SoundManager
    创建 AnimationManager
    创建 BoardCanvas
    创建 CuteButton 列按钮
    播放启动音效

列按钮点击:
    调用 game_controller.can_make_move() 检查
    如果不可以: 返回
    
    调用 game_controller.validate_move() 验证
    如果不可行:
        播放错误音效
        显示提示
        返回
    
    播放落子音效
    调用 game_controller.start_animation()
    播放落子动画
    动画完成后:
        调用 game_controller.end_animation()
        调用 game_controller.execute_move() 执行落子
        更新棋盘显示
        检查游戏结束
```

## 5. 架构原则

### 5.1 职责分离

- **game 包**：包含所有游戏逻辑和流程控制
  - `Game`：核心游戏逻辑（落子、胜负判断）
  - `GameController`：流程控制（动画协调、状态管理）
  
- **gui 包**：只负责界面展示和用户交互
  - 不直接处理游戏逻辑
  - 通过 `GameController` 接口与游戏交互

### 5.2 测试策略

由于只是代码重构，不涉及功能变更：
- 运行全量现有测试确保功能正常
- 无需新增测试用例（功能未变）

## 6. 文件清单

| 文件 | 说明 |
|-----|------|
| game/game_controller.py | 新增，游戏流程控制器 |
| gui/constants.py | 新建，提取所有常量 |
| gui/cute_button.py | 新建，按钮组件 |
| gui/sound_manager.py | 新建，音效管理 |
| gui/animation.py | 新建，动画管理 |
| gui/board_canvas.py | 新建，棋盘画布 |
| gui/main_window.py | 重构，使用 GameController |
