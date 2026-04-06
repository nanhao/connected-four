"""
主窗口模块（组件化版本）

整合各组件实现四子棋主窗口。
特色：emoji 棋子、落子动画、音效、粉色可爱主题
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

# 处理导入路径（支持直接运行和作为包导入）
try:
    # 作为包导入时使用相对导入
    from .constants import (
        COLOR_BG, COLOR_TEXT, COLOR_STATUS_BG,
        EMOJI_ARROW, EMOJI_PLAYER1, EMOJI_PLAYER2,
        FONT_TITLE, FONT_STATUS, FONT_HELP,
        CELL_SIZE, BOARD_PADDING, GAME_TITLE, WINDOW_TITLE
    )
    from .cute_button import CuteButton
    from .sound_manager import SoundManager
    from .animation import AnimationManager
    from .board_canvas import BoardCanvas
    from game.game_controller import GameController
    from game.player import Player
except ImportError:
    # 直接运行时添加路径并使用绝对导入
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
    from gui.constants import (
        COLOR_BG, COLOR_TEXT, COLOR_STATUS_BG,
        EMOJI_ARROW, EMOJI_PLAYER1, EMOJI_PLAYER2,
        FONT_TITLE, FONT_STATUS, FONT_HELP,
        CELL_SIZE, BOARD_PADDING, GAME_TITLE, WINDOW_TITLE
    )
    from gui.cute_button import CuteButton
    from gui.sound_manager import SoundManager
    from gui.animation import AnimationManager
    from gui.board_canvas import BoardCanvas
    from game.game_controller import GameController
    from game.player import Player


class MainWindow:
    """
    四子棋主窗口类（组件化版本）
    
    整合各组件（音效、动画、棋盘、按钮）实现完整的游戏界面。
    所有游戏流程控制逻辑已移至 game 包的 GameController 中。
    
    Attributes:
        _root: Tkinter 根窗口
        _game_controller: 游戏流程控制器
        _sound_manager: 音效管理器
        _animation_manager: 动画管理器
        _board_canvas: 棋盘画布组件
        _status_label: 状态标签
    """
    
    def __init__(self):
        """
        初始化主窗口
        
        创建 Tkinter 窗口、游戏控制器和各组件。
        """
        # 创建主窗口
        self._root = tk.Tk()
        self._root.title(WINDOW_TITLE)
        self._root.resizable(False, False)
        self._root.configure(bg=COLOR_BG)
        
        # 创建游戏流程控制器（替代直接的 Game 实例）
        self._game_controller = GameController()
        
        # 创建各组件
        self._sound_manager = SoundManager()
        self._animation_manager = None  # 在创建画布后初始化
        self._board_canvas = None
        self._status_label = None
        
        # 创建界面
        self._create_widgets()
        
        # 初始化动画管理器
        self._animation_manager = AnimationManager(
            self._board_canvas.get_canvas(),
            self._root
        )
        
        # 更新状态显示
        self._update_status()
        
        # 播放启动音效
        self._sound_manager.play('start')
    
    def _create_widgets(self):
        """
        创建界面组件
        
        创建标题、状态栏、列按钮、棋盘和说明标签。
        """
        # 创建主框架
        main_frame = tk.Frame(
            self._root,
            padx=20,
            pady=20,
            bg=COLOR_BG
        )
        main_frame.pack()
        
        # 创建标题标签
        title_label = tk.Label(
            main_frame,
            text=GAME_TITLE,
            font=FONT_TITLE,
            fg=COLOR_TEXT,
            bg=COLOR_BG
        )
        title_label.pack(pady=(0, 10))
        
        # 创建状态标签
        self._status_label = tk.Label(
            main_frame,
            text="",
            font=FONT_STATUS,
            fg=COLOR_TEXT,
            bg=COLOR_STATUS_BG,
            padx=20,
            pady=5,
            relief=tk.RAISED,
            bd=2
        )
        self._status_label.pack(pady=(0, 15))
        
        # 创建列按钮画布（与棋盘完全对齐）
        # 使用 Canvas 而不是 Frame，可以精确控制位置
        button_canvas_width = CELL_SIZE * 7 + BOARD_PADDING * 2
        button_canvas_height = 60
        
        button_canvas = tk.Canvas(
            main_frame,
            width=button_canvas_width,
            height=button_canvas_height,
            bg=COLOR_BG,
            highlightthickness=0
        )
        button_canvas.pack(pady=(0, 10))
        
        # 在画布上创建 7 个按钮，精确对齐棋盘列
        self._column_buttons = []
        for col in range(7):
            x = BOARD_PADDING + col * CELL_SIZE + CELL_SIZE // 2
            y = button_canvas_height // 2
            
            # 创建按钮放置在画布上
            btn = CuteButton.create(
                main_frame,
                f"{EMOJI_ARROW}\n{col + 1}",
                lambda c=col: self._on_column_click(c),
                width=5,
                height=2
            )
            
            # 使用 place 精确放置按钮
            btn.place(
                in_=button_canvas,
                x=x - 25,  # 按钮宽度的一半（约50像素）
                y=y - 25,  # 按钮高度的一半
                width=50,
                height=50
            )
            self._column_buttons.append(btn)
        
        # 创建棋盘画布
        self._board_canvas = BoardCanvas(main_frame)
        self._board_canvas.pack(pady=15)
        
        # 创建说明标签
        help_label = tk.Label(
            main_frame,
            text=f"{EMOJI_PLAYER1} 玩家1    vs    {EMOJI_PLAYER2} 玩家2",
            font=FONT_HELP,
            fg=COLOR_TEXT,
            bg=COLOR_BG
        )
        help_label.pack(pady=(5, 0))
    
    def _on_column_click(self, col: int):
        """
        列按钮点击事件处理
        
        处理玩家点击列按钮的事件，所有流程控制由 GameController 处理。
        
        Args:
            col: 列索引（0-6）
        """
        # 检查是否可以落子（由 GameController 处理）
        if not self._game_controller.can_make_move():
            return
        
        # 验证落子是否可行（由 GameController 处理）
        valid, test_row = self._game_controller.validate_move(col)
        
        if not valid:
            # 列已满
            self._sound_manager.play('error')
            messagebox.showwarning(
                "⚠️ 提示",
                f"第 {col + 1} 列已满，请选择其他列！",
                icon='warning'
            )
            return
        
        # 播放落子音效
        self._sound_manager.play('drop')
        
        # 标记动画开始
        self._game_controller.start_animation()
        player = self._game_controller.get_current_player()
        
        def on_animation_complete():
            """动画完成后的回调"""
            self._game_controller.end_animation()
            success, row, game_over = self._game_controller.execute_move(col)
            
            if success:
                self._board_canvas.update_cell(row, col, player)
                
                if game_over:
                    self._handle_game_over()
                else:
                    self._update_status()
        
        self._animation_manager.animate_drop(
            test_row, col, player,
            CELL_SIZE, BOARD_PADDING,
            on_animation_complete
        )
    
    def _update_status(self):
        """
        更新状态标签
        
        显示当前玩家回合信息。
        """
        player = self._game_controller.get_current_player()
        
        if player == Player.ONE:
            text = f"{EMOJI_PLAYER1} 玩家1的回合"
            color = "#E65100"  # 深橙色，森林风格
        else:
            text = f"{EMOJI_PLAYER2} 玩家2的回合"
            color = "#5D4037"  # 深棕色，森林风格
        
        self._status_label.config(text=text, fg=color)
    
    def _handle_game_over(self):
        """
        处理游戏结束
        
        显示获胜或平局信息。
        """
        winner = self._game_controller.get_winner()
        
        if winner == Player.ONE:
            self._sound_manager.play('win')
            text = f"🎉 {EMOJI_PLAYER1} 玩家1获胜！🎉"
            color = "#E65100"
            messagebox.showinfo(
                "🎊 游戏结束 🎊",
                f"{EMOJI_PLAYER1} 恭喜玩家1获胜！喵~",
                icon='info'
            )
        elif winner == Player.TWO:
            self._sound_manager.play('win')
            text = f"🎉 {EMOJI_PLAYER2} 玩家2获胜！🎉"
            color = "#5D4037"
            messagebox.showinfo(
                "🎊 游戏结束 🎊",
                f"{EMOJI_PLAYER2} 恭喜玩家2获胜！汪！",
                icon='info'
            )
        else:
            self._sound_manager.play('draw')
            text = "🤝 平局！"
            color = COLOR_TEXT
            messagebox.showinfo(
                "🎊 游戏结束 🎊",
                "🤝 棋盘已满，平局！",
                icon='info'
            )
        
        self._status_label.config(text=text, fg=color)
    
    def run(self):
        """
        启动主循环
        
        启动 Tkinter 主事件循环。
        """
        self._root.mainloop()


def main():
    """
    主函数
    
    创建并运行主窗口。
    """
    window = MainWindow()
    window.run()


if __name__ == "__main__":
    main()
