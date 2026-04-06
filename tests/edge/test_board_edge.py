"""
Board 类边缘测试用例
测试边界条件、异常输入、复杂场景
"""

import unittest
import sys
import os

# 添加 source 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'source'))

from game.board import Board
from game.player import Player


class TestBoardInvalidInput(unittest.TestCase):
    """测试无效输入处理"""
    
    def test_drop_piece_negative_column(self):
        """测试负列索引"""
        board = Board()
        
        result = board.drop_piece(-1, Player.ONE)
        
        self.assertEqual(result, -1)
    
    def test_drop_piece_column_too_large(self):
        """测试列索引超出范围"""
        board = Board()
        
        result = board.drop_piece(7, Player.ONE)
        
        self.assertEqual(result, -1)
    
    def test_get_cell_negative_indices(self):
        """测试获取负索引格子"""
        board = Board()
        
        # 应该返回 EMPTY 或处理异常
        result = board.get_cell(-1, 0)
        
        self.assertEqual(result, Player.EMPTY)
    
    def test_get_cell_out_of_bounds(self):
        """测试获取越界格子"""
        board = Board()
        
        result1 = board.get_cell(6, 0)
        result2 = board.get_cell(0, 7)
        
        self.assertEqual(result1, Player.EMPTY)
        self.assertEqual(result2, Player.EMPTY)


class TestBoardBoundaryConditions(unittest.TestCase):
    """测试边界条件"""
    
    def test_drop_piece_at_column_zero(self):
        """测试在第 0 列（最左）落子"""
        board = Board()
        
        row = board.drop_piece(0, Player.ONE)
        
        self.assertEqual(row, 0)
        self.assertEqual(board.get_cell(0, 0), Player.ONE)
    
    def test_drop_piece_at_last_column(self):
        """测试在第 6 列（最右）落子"""
        board = Board()
        
        row = board.drop_piece(6, Player.ONE)
        
        self.assertEqual(row, 0)
        self.assertEqual(board.get_cell(0, 6), Player.ONE)
    
    def test_fill_single_column_completely(self):
        """测试完全填满单列"""
        board = Board()
        
        for i in range(6):
            row = board.drop_piece(3, Player.ONE if i % 2 == 0 else Player.TWO)
            self.assertEqual(row, i)
        
        # 该列应该已满
        self.assertEqual(board.drop_piece(3, Player.ONE), -1)
    
    def test_fill_last_row(self):
        """测试填满最顶行（第 5 行）"""
        board = Board()
        
        # 在每列落子 6 次，填满整个棋盘
        for row in range(6):
            for col in range(7):
                result = board.drop_piece(col, Player.ONE if (row + col) % 2 == 0 else Player.TWO)
                self.assertNotEqual(result, -1)
        
        # 检查最顶行有棋子
        self.assertNotEqual(board.get_cell(5, 0), Player.EMPTY)


class TestBoardWinEdgeCases(unittest.TestCase):
    """测试获胜检测边界情况"""
    
    def test_win_at_boundary_column_zero(self):
        """测试在最左列形成四连"""
        board = Board()
        
        # 在第 0-3 列形成横向四连
        for col in range(4):
            board.drop_piece(col, Player.ONE)
        
        self.assertTrue(board.check_win(0, 0))
    
    def test_win_at_boundary_column_six(self):
        """测试在最右列形成四连"""
        board = Board()
        
        # 在第 3-6 列形成横向四连
        for col in range(3, 7):
            board.drop_piece(col, Player.ONE)
        
        self.assertTrue(board.check_win(0, 6))
    
    def test_win_at_top_row(self):
        """测试在最顶行形成四连"""
        board = Board()
        
        # 先填满前 5 行
        for row in range(5):
            for col in range(4):
                board.drop_piece(col, Player.TWO if row % 2 == 0 else Player.ONE)
        
        # 在第 5 行形成横向四连
        for col in range(4):
            board.drop_piece(col, Player.ONE)
        
        self.assertTrue(board.check_win(5, 3))
    
    def test_almost_win_three_with_gap(self):
        """测试三子间隔一子再一子（不是四连）"""
        board = Board()
        
        # 模式：玩家1, 玩家2, 玩家1, 玩家1, 玩家1
        board.drop_piece(0, Player.ONE)
        board.drop_piece(1, Player.TWO)
        board.drop_piece(2, Player.ONE)
        board.drop_piece(3, Player.ONE)
        board.drop_piece(4, Player.ONE)
        
        self.assertFalse(board.check_win(0, 4))
    
    def test_win_with_more_than_four(self):
        """测试超过四连（五连）"""
        board = Board()
        
        # 横向五连
        for col in range(5):
            board.drop_piece(col, Player.ONE)
        
        # 检查任意位置都是获胜
        self.assertTrue(board.check_win(0, 2))
        self.assertTrue(board.check_win(0, 4))


class TestBoardMixedScenarios(unittest.TestCase):
    """测试混合场景"""
    
    def test_multiple_wins_same_board(self):
        """测试多个获胜线同时存在"""
        board = Board()
        
        # 构建纵向四连在第0列
        for i in range(4):
            board.drop_piece(0, Player.ONE)
        
        self.assertTrue(board.check_win(3, 0))  # 纵向获胜
    
    def test_no_win_with_blocked_lines(self):
        """测试被阻挡的连线"""
        board = Board()
        
        # 三个玩家1的棋子被玩家2阻挡
        board.drop_piece(0, Player.ONE)
        board.drop_piece(1, Player.ONE)
        board.drop_piece(2, Player.ONE)
        board.drop_piece(3, Player.TWO)  # 阻挡
        
        self.assertFalse(board.check_win(0, 2))


class TestBoardResetEdgeCases(unittest.TestCase):
    """测试重置边界情况"""
    
    def test_reset_empty_board(self):
        """测试重置空棋盘"""
        board = Board()
        
        board.reset()
        
        self.assertFalse(board.is_full())
        self.assertEqual(board.get_valid_columns(), [0, 1, 2, 3, 4, 5, 6])
    
    def test_reset_after_win(self):
        """测试获胜后重置"""
        board = Board()
        
        # 形成获胜
        for col in range(4):
            board.drop_piece(col, Player.ONE)
        
        self.assertTrue(board.check_win(0, 3))
        
        board.reset()
        
        # 检查重置后状态
        self.assertEqual(board.get_cell(0, 3), Player.EMPTY)
        self.assertEqual(board.get_valid_columns(), [0, 1, 2, 3, 4, 5, 6])


if __name__ == '__main__':
    unittest.main()
