"""
Board 类主流程测试用例
测试棋盘的核心功能：落子、获胜检测、棋盘状态
"""

import unittest
import sys
import os

# 添加 source 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'source'))

from game.board import Board
from game.player import Player


class TestBoardInit(unittest.TestCase):
    """测试棋盘初始化"""
    
    def test_board_initializes_with_correct_size(self):
        """测试棋盘初始化为 6x7 的全空棋盘"""
        board = Board()
        
        self.assertEqual(board.ROWS, 6)
        self.assertEqual(board.COLS, 7)
        
        # 检查所有格子为空
        for row in range(board.ROWS):
            for col in range(board.COLS):
                self.assertEqual(board.get_cell(row, col), Player.EMPTY)


class TestBoardDropPiece(unittest.TestCase):
    """测试落子功能"""
    
    def test_drop_piece_in_empty_column(self):
        """测试在空列落子，棋子应落在最底部（第0行）"""
        board = Board()
        
        row = board.drop_piece(3, Player.ONE)
        
        self.assertEqual(row, 0)
        self.assertEqual(board.get_cell(0, 3), Player.ONE)
    
    def test_drop_piece_stacks_in_column(self):
        """测试同一列多次落子，棋子应堆叠"""
        board = Board()
        
        row1 = board.drop_piece(2, Player.ONE)
        row2 = board.drop_piece(2, Player.TWO)
        row3 = board.drop_piece(2, Player.ONE)
        
        self.assertEqual(row1, 0)
        self.assertEqual(row2, 1)
        self.assertEqual(row3, 2)
        self.assertEqual(board.get_cell(0, 2), Player.ONE)
        self.assertEqual(board.get_cell(1, 2), Player.TWO)
        self.assertEqual(board.get_cell(2, 2), Player.ONE)
    
    def test_drop_piece_in_full_column_returns_minus_one(self):
        """测试在已满的列落子，应返回 -1"""
        board = Board()
        
        # 填满第 4 列
        for i in range(6):
            board.drop_piece(4, Player.ONE if i % 2 == 0 else Player.TWO)
        
        # 再次尝试落子
        result = board.drop_piece(4, Player.ONE)
        
        self.assertEqual(result, -1)


class TestBoardValidColumns(unittest.TestCase):
    """测试获取可落子列"""
    
    def test_get_valid_columns_all_empty(self):
        """测试空棋盘时所有列都可落子"""
        board = Board()
        
        valid_cols = board.get_valid_columns()
        
        self.assertEqual(valid_cols, [0, 1, 2, 3, 4, 5, 6])
    
    def test_get_valid_columns_some_full(self):
        """测试部分列满时返回正确的可落子列"""
        board = Board()
        
        # 填满第 1 列和第 5 列
        for i in range(6):
            board.drop_piece(1, Player.ONE)
            board.drop_piece(5, Player.TWO)
        
        valid_cols = board.get_valid_columns()
        
        self.assertEqual(valid_cols, [0, 2, 3, 4, 6])


class TestBoardHorizontalWin(unittest.TestCase):
    """测试横向获胜检测"""
    
    def test_horizontal_four_in_a_row_wins(self):
        """测试横向四连获胜"""
        board = Board()
        
        # 玩家1在第0行前4列落子
        for col in range(4):
            board.drop_piece(col, Player.ONE)
        
        is_win = board.check_win(0, 3)
        
        self.assertTrue(is_win)
    
    def test_horizontal_three_in_a_row_not_win(self):
        """测试横向三连未获胜"""
        board = Board()
        
        # 玩家1在第0列、第1列、第2列落子（只有3个）
        for col in range(3):
            board.drop_piece(col, Player.ONE)
        
        is_win = board.check_win(0, 2)
        
        self.assertFalse(is_win)


class TestBoardVerticalWin(unittest.TestCase):
    """测试纵向获胜检测"""
    
    def test_vertical_four_in_a_row_wins(self):
        """测试纵向四连获胜"""
        board = Board()
        
        # 玩家1在第3列落子4次
        for i in range(4):
            board.drop_piece(3, Player.ONE)
        
        is_win = board.check_win(3, 3)
        
        self.assertTrue(is_win)
    
    def test_vertical_three_in_a_row_not_win(self):
        """测试纵向三连未获胜"""
        board = Board()
        
        # 玩家1在第3列落子3次
        for i in range(3):
            board.drop_piece(3, Player.ONE)
        
        is_win = board.check_win(2, 3)
        
        self.assertFalse(is_win)


class TestBoardDiagonalWin(unittest.TestCase):
    """测试对角线获胜检测"""
    
    def test_diagonal_down_right_wins(self):
        """测试右下对角线四连获胜"""
        board = Board()
        
        # 构建右下对角线（从左上到右下）：
        # 需要在 (0,0), (1,1), (2,2), (3,3) 位置形成四连
        # 第0列：1个棋子（行0）- 玩家1
        # 第1列：2个棋子，第1行是玩家1
        # 第2列：3个棋子，第2行是玩家1
        # 第3列：4个棋子，第3行是玩家1
        board.drop_piece(0, Player.ONE)
        
        board.drop_piece(1, Player.TWO)
        board.drop_piece(1, Player.ONE)
        
        board.drop_piece(2, Player.TWO)
        board.drop_piece(2, Player.TWO)
        board.drop_piece(2, Player.ONE)
        
        board.drop_piece(3, Player.TWO)
        board.drop_piece(3, Player.TWO)
        board.drop_piece(3, Player.TWO)
        board.drop_piece(3, Player.ONE)
        
        is_win = board.check_win(3, 3)
        
        self.assertTrue(is_win)
    
    def test_diagonal_down_left_wins(self):
        """测试左下对角线四连获胜"""
        board = Board()
        
        # 构建左下对角线（从右上到左下）：
        # 需要在 (0,6), (1,5), (2,4), (3,3) 位置形成四连
        # 第6列：1个棋子（行0）- 玩家1
        # 第5列：2个棋子，第1行是玩家1
        # 第4列：3个棋子，第2行是玩家1
        # 第3列：4个棋子，第3行是玩家1
        board.drop_piece(6, Player.ONE)
        
        board.drop_piece(5, Player.TWO)
        board.drop_piece(5, Player.ONE)
        
        board.drop_piece(4, Player.TWO)
        board.drop_piece(4, Player.TWO)
        board.drop_piece(4, Player.ONE)
        
        board.drop_piece(3, Player.TWO)
        board.drop_piece(3, Player.TWO)
        board.drop_piece(3, Player.TWO)
        board.drop_piece(3, Player.ONE)
        
        is_win = board.check_win(3, 3)
        
        self.assertTrue(is_win)


class TestBoardIsFull(unittest.TestCase):
    """测试棋盘是否已满"""
    
    def test_empty_board_not_full(self):
        """测试空棋盘未满"""
        board = Board()
        
        self.assertFalse(board.is_full())
    
    def test_full_board_is_full(self):
        """测试满棋盘返回已满"""
        board = Board()
        
        # 填满整个棋盘
        for col in range(7):
            for row in range(6):
                board.drop_piece(col, Player.ONE if (col + row) % 2 == 0 else Player.TWO)
        
        self.assertTrue(board.is_full())


class TestBoardReset(unittest.TestCase):
    """测试重置棋盘"""
    
    def test_reset_clears_board(self):
        """测试重置后棋盘为空"""
        board = Board()
        
        # 落几个子
        board.drop_piece(0, Player.ONE)
        board.drop_piece(3, Player.TWO)
        board.drop_piece(6, Player.ONE)
        
        # 重置
        board.reset()
        
        # 检查所有格子为空
        for row in range(board.ROWS):
            for col in range(board.COLS):
                self.assertEqual(board.get_cell(row, col), Player.EMPTY)


if __name__ == '__main__':
    unittest.main()
