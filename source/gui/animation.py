"""
动画效果管理模块

提供落子动画等视觉效果。
"""

from .constants import (
    ANIMATION_DURATION, ANIMATION_STEPS, 
    EMOJI_PLAYER1, EMOJI_PLAYER2, FONT_EMOJI
)
from game.player import Player


class AnimationManager:
    """
    动画管理器
    
    管理游戏中的各种动画效果。
    
    Attributes:
        _canvas: Tkinter 画布
        _root: Tkinter 根窗口
        _animating: 是否正在播放动画
    """
    
    def __init__(self, canvas, root):
        """
        初始化动画管理器
        
        Args:
            canvas: Tkinter 画布组件
            root: Tkinter 根窗口
        """
        self._canvas = canvas
        self._root = root
        self._animating = False
    
    def is_animating(self) -> bool:
        """
        检查是否正在播放动画
        
        Returns:
            如果正在动画返回 True，否则返回 False
        """
        return self._animating
    
    def animate_drop(self, target_row: int, col: int, player: int,
                     cell_size: int, board_padding: int, 
                     on_complete=None):
        """
        播放落子动画
        
        棋子从顶部落下到目标位置，带轻微弹跳效果。
        
        Args:
            target_row: 目标行（0-5）
            col: 列索引（0-6）
            player: 玩家（Player.ONE 或 Player.TWO）
            cell_size: 格子大小
            board_padding: 棋盘边距
            on_complete: 动画完成后的回调函数（可选）
        """
        self._animating = True
        
        # 获取 emoji
        emoji = EMOJI_PLAYER1 if player == Player.ONE else EMOJI_PLAYER2
        
        # 计算位置
        x = board_padding + col * cell_size + cell_size // 2
        start_y = board_padding + cell_size // 2  # 顶部
        target_y = board_padding + (5 - target_row) * cell_size + cell_size // 2
        
        # 创建临时动画对象
        anim_id = self._canvas.create_text(
            x, start_y,
            text=emoji,
            font=FONT_EMOJI
        )
        
        # 动画参数
        step_delay = ANIMATION_DURATION // ANIMATION_STEPS
        
        def animate_step(step):
            if step <= ANIMATION_STEPS:
                # 计算当前位置（添加弹跳效果）
                progress = step / ANIMATION_STEPS
                
                if progress < 0.8:
                    # 正常下落阶段
                    current_y = start_y + (target_y - start_y) * (progress / 0.8)
                else:
                    # 弹跳阶段
                    bounce = (progress - 0.8) / 0.2
                    current_y = target_y - 10 * (1 - bounce) * bounce * 4
                
                self._canvas.coords(anim_id, x, current_y)
                self._root.after(step_delay, lambda: animate_step(step + 1))
            else:
                # 动画完成
                self._canvas.delete(anim_id)
                self._animating = False
                if on_complete:
                    on_complete()
        
        # 开始动画
        animate_step(0)
