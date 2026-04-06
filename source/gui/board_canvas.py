"""
棋盘画布组件模块

提供棋盘显示和棋子管理功能。
"""

import tkinter as tk
from .constants import (
    CELL_SIZE, BOARD_PADDING, COLOR_BOARD, COLOR_CELL_BG, COLOR_CELL_OUTLINE,
    COLOR_PIECE_P1, COLOR_PIECE_P2, COLOR_PIECE_EMPTY,
    EMOJI_PLAYER1, EMOJI_PLAYER2, EMOJI_EMPTY, FONT_EMOJI, COLOR_BUTTON
)
from game.player import Player


class BoardCanvas:
    """
    棋盘画布组件
    
    管理棋盘的显示，包括格子背景、emoji 棋子等。
    每个格子包含两个元素：背景圆形（颜色区分玩家）和 emoji 文本。
    
    Attributes:
        _canvas: Tkinter 画布
        _cell_bg: 格子背景字典，键为 (row, col)，值为背景圆 id
        _cell_text: 格子文本字典，键为 (row, col)，值为文本 id
        _cell_size: 格子大小
        _board_padding: 棋盘边距
    """
    
    def __init__(self, parent, cell_size=CELL_SIZE, board_padding=BOARD_PADDING):
        """
        初始化棋盘画布
        
        Args:
            parent: 父组件
            cell_size: 格子大小
            board_padding: 棋盘边距
        """
        self._cell_size = cell_size
        self._board_padding = board_padding
        self._cell_bg = {}      # 背景圆形
        self._cell_text = {}    # emoji 文本
        
        # 创建画布
        canvas_width = cell_size * 7 + board_padding * 2
        canvas_height = cell_size * 6 + board_padding * 2
        
        self._canvas = tk.Canvas(
            parent,
            width=canvas_width,
            height=canvas_height,
            bg=COLOR_BOARD,
            highlightthickness=4,
            highlightbackground=COLOR_BUTTON
        )
        
        # 绘制棋盘
        self._draw_board()
    
    def get_canvas(self) -> tk.Canvas:
        """
        获取画布组件
        
        Returns:
            Tkinter 画布
        """
        return self._canvas
    
    def pack(self, **kwargs):
        """
        包装画布的 pack 方法
        
        Args:
            **kwargs: pack 参数
        """
        self._canvas.pack(**kwargs)
    
    def _draw_board(self):
        """
        绘制棋盘格子
        
        绘制 6x7 个格子，每个格子包含背景圆形（区分玩家）和 emoji 文本。
        """
        for row in range(6):
            for col in range(7):
                x, y = self.get_cell_position(row, col)
                
                # 绘制棋子背景圆形（带颜色区分）
                margin = 4
                bg_radius = self._cell_size // 2 - margin
                bg_id = self._canvas.create_oval(
                    x - bg_radius, y - bg_radius,
                    x + bg_radius, y + bg_radius,
                    fill=COLOR_PIECE_EMPTY,  # 初始为空位颜色
                    outline=COLOR_CELL_OUTLINE,
                    width=2
                )
                
                # 创建 emoji 文本（初始为空位）
                text_id = self._canvas.create_text(
                    x, y,
                    text=EMOJI_EMPTY,
                    font=FONT_EMOJI
                )
                
                # 保存引用
                self._cell_bg[(row, col)] = bg_id
                self._cell_text[(row, col)] = text_id
    
    def get_cell_position(self, row: int, col: int) -> tuple[int, int]:
        """
        获取格子的坐标位置
        
        Args:
            row: 行索引（0-5）
            col: 列索引（0-6）
        
        Returns:
            (x, y) 坐标元组
        """
        x = self._board_padding + col * self._cell_size + self._cell_size // 2
        y = self._board_padding + (5 - row) * self._cell_size + self._cell_size // 2
        return x, y
    
    def update_cell(self, row: int, col: int, player: int):
        """
        更新指定格子的 emoji 和背景色
        
        Args:
            row: 行索引
            col: 列索引
            player: 玩家（Player.ONE, Player.TWO 或 Player.EMPTY）
        """
        if (row, col) not in self._cell_text:
            return
        
        bg_id = self._cell_bg[(row, col)]
        text_id = self._cell_text[(row, col)]
        
        # 根据玩家设置 emoji 和背景色
        if player == Player.ONE:
            emoji = EMOJI_PLAYER1
            bg_color = COLOR_PIECE_P1  # 暖橙色
        elif player == Player.TWO:
            emoji = EMOJI_PLAYER2
            bg_color = COLOR_PIECE_P2  # 暖棕色
        else:
            emoji = EMOJI_EMPTY
            bg_color = COLOR_PIECE_EMPTY  # 浅米色
        
        # 更新背景色和文本
        self._canvas.itemconfig(bg_id, fill=bg_color)
        self._canvas.itemconfig(text_id, text=emoji)
    
    def create_animation_piece(self, col: int, player: int) -> int:
        """
        创建用于动画的临时棋子
        
        Args:
            col: 列索引
            player: 玩家
        
        Returns:
            Canvas 上的对象 id
        """
        emoji = EMOJI_PLAYER1 if player == Player.ONE else EMOJI_PLAYER2
        x = self._board_padding + col * self._cell_size + self._cell_size // 2
        start_y = self._board_padding + self._cell_size // 2
        
        return self._canvas.create_text(
            x, start_y,
            text=emoji,
            font=FONT_EMOJI
        )
    
    def move_piece(self, piece_id: int, x: int, y: int):
        """
        移动棋子到指定位置
        
        Args:
            piece_id: 棋子对象 id
            x: x 坐标
            y: y 坐标
        """
        self._canvas.coords(piece_id, x, y)
    
    def delete_piece(self, piece_id: int):
        """
        删除棋子
        
        Args:
            piece_id: 棋子对象 id
        """
        self._canvas.delete(piece_id)
