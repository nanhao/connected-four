"""
GUI package - 四子棋图形界面（组件化版本）

此包包含四子棋的图形用户界面，使用 Tkinter 实现。
采用组件化架构，各功能模块独立。

组件：
- constants: 常量定义
- cute_button: 可爱按钮组件
- sound_manager: 音效管理器
- animation: 动画效果管理
- board_canvas: 棋盘画布组件
- main_window: 主窗口（整合各组件）
"""

from .main_window import MainWindow
from .constants import *
from .cute_button import CuteButton
from .sound_manager import SoundManager
from .animation import AnimationManager
from .board_canvas import BoardCanvas

__all__ = [
    'MainWindow',
    'CuteButton',
    'SoundManager',
    'AnimationManager',
    'BoardCanvas'
]
