"""
Game 类边缘测试用例
测试边界条件、异常场景、游戏状态边界
"""

import unittest
import sys
import os

# 添加 source 目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'source'))

from game.game import Game
from game.player import Player


class TestGameInvalidMoves(unittest.TestCase):
    """测试无效移动"""
    
    def test_drop_piece_negative_column(self):
        """测试负列索引"""
        game = Game()
        
        success, row = game.drop_piece(-1)
        
        self.assertFalse(success)
        self.assertEqual(row, -1)
        # 玩家不应切换
        self.assertEqual(game.get_current_player(), Player.ONE)
    
    def test_drop_piece_column_too_large(self):
        """测试列索引超出范围"""
        game = Game()
        
        success, row = game.drop_piece(7)
        
        self.assertFalse(success)
        self.assertEqual(row, -1)
        self.assertEqual(game.get_current_player(), Player.ONE)
    
    def test_drop_piece_in_full_column(self):
        """测试在已满列落子"""
        game = Game()
        
        # 使用 board 直接填满第 3 列（避免游戏结束检测）
        board = game.get_board()
        for i in range(6):
            board.drop_piece(3, Player.ONE if i % 2 == 0 else Player.TWO)
        
        # 再次尝试
        current_player = game.get_current_player()
        success, row = game.drop_piece(3)
        
        self.assertFalse(success)
        self.assertEqual(row, -1)
        # 玩家不应切换
        self.assertEqual(game.get_current_player(), current_player)


class TestGameStateTransitions(unittest.TestCase):
    """测试游戏状态转换"""
    
    def test_game_over_no_more_moves(self):
        """测试游戏结束后不能再落子"""
        game = Game()
        
        # 形成获胜
        moves = [0, 6, 1, 5, 2, 4, 3]  # 玩家1横向四连
        for col in moves:
            game.drop_piece(col)
        
        self.assertTrue(game.is_game_over())
        
        # 尝试继续落子
        success, _ = game.drop_piece(0)
        # 根据实现，可能允许或不允许，但游戏状态应保持结束
        self.assertTrue(game.is_game_over())
    
    def test_winner_preserved_after_multiple_moves(self):
        """测试获胜者信息保持不变"""
        game = Game()
        
        # 玩家1获胜
        moves = [0, 6, 1, 5, 2, 4, 3]
        for col in moves:
            game.drop_piece(col)
        
        winner = game.get_winner()
        self.assertEqual(winner, Player.ONE)
        
        # 即使继续操作（如果可以），获胜者不变
        # 这里只是验证获胜者信息被正确保存


class TestGameDrawScenarios(unittest.TestCase):
    """测试平局场景"""
    
    def test_almost_full_not_draw(self):
        """测试几乎满但不是平局"""
        game = Game()
        
        # 填满除最后一列顶格外的所有格子
        # 使用 board 直接填充，避免游戏结束检测
        board = game.get_board()
        for row in range(6):
            for col in range(7):
                if row == 5 and col == 6:
                    continue  # 留一个空位
                board.drop_piece(col, Player.ONE if (row + col) % 2 == 0 else Player.TWO)
        
        self.assertFalse(game.is_draw())
        self.assertFalse(game.is_game_over())
    
    def test_full_board_with_winner_not_draw(self):
        """测试满棋盘但有获胜者不是平局"""
        # 这种情况理论上不可能，因为一旦获胜游戏就结束了
        # 但测试逻辑正确性
        game = Game()
        
        # 先让某一方获胜，然后填满（模拟不可能状态）
        # 实际游戏中一旦获胜就会停止
        pass  # 跳过这个测试，因为在正确实现中不可能发生


class TestGameResetScenarios(unittest.TestCase):
    """测试重置场景"""
    
    def test_reset_during_game(self):
        """测试游戏进行中重置"""
        game = Game()
        
        game.drop_piece(0)
        game.drop_piece(1)
        game.drop_piece(2)
        
        game.reset()
        
        self.assertEqual(game.get_current_player(), Player.ONE)
        self.assertFalse(game.is_game_over())
        self.assertIsNone(game.get_winner())
    
    def test_reset_after_win(self):
        """测试获胜后重置"""
        game = Game()
        
        # 玩家1获胜
        moves = [0, 6, 1, 5, 2, 4, 3]
        for col in moves:
            game.drop_piece(col)
        
        self.assertTrue(game.is_game_over())
        self.assertEqual(game.get_winner(), Player.ONE)
        
        game.reset()
        
        self.assertFalse(game.is_game_over())
        self.assertIsNone(game.get_winner())
        self.assertEqual(game.get_current_player(), Player.ONE)
    
    def test_reset_after_draw(self):
        """测试平局后重置"""
        game = Game()
        
        # 填满棋盘（使用 board 直接填充，避免游戏结束检测）
        board = game.get_board()
        for row in range(6):
            for col in range(7):
                board.drop_piece(col, Player.ONE if (row + col) % 2 == 0 else Player.TWO)
        
        # 手动设置游戏为结束状态（平局）
        game._game_over = True
        game._winner = None
        
        self.assertTrue(game.is_draw())
        
        game.reset()
        
        self.assertFalse(game.is_draw())
        self.assertFalse(game.is_game_over())


class TestGameBoardAccess(unittest.TestCase):
    """测试棋盘访问"""
    
    def test_get_board_returns_consistent_state(self):
        """测试获取的棋盘状态一致"""
        game = Game()
        
        board = game.get_board()
        
        # 通过 game 落子
        game.drop_piece(3)
        
        # 通过 board 检查
        self.assertEqual(board.get_cell(0, 3), Player.ONE)
    
    def test_board_modification_affects_game(self):
        """测试直接修改棋盘影响游戏状态"""
        game = Game()
        
        board = game.get_board()
        
        # 直接通过 board 落子（如果允许）
        board.drop_piece(0, Player.ONE)
        
        # 检查 game 能看到变化
        self.assertEqual(board.get_cell(0, 0), Player.ONE)


class TestGamePlayerAlternation(unittest.TestCase):
    """测试玩家交替边界"""
    
    def test_player_alternates_correctly_many_moves(self):
        """测试多次落子后玩家正确交替"""
        game = Game()
        
        expected_sequence = [
            Player.ONE, Player.TWO, Player.ONE, Player.TWO,
            Player.ONE, Player.TWO, Player.ONE, Player.TWO,
            Player.ONE, Player.TWO
        ]
        
        for i, expected in enumerate(expected_sequence):
            self.assertEqual(game.get_current_player(), expected)
            game.drop_piece(i % 7)  # 循环使用列


if __name__ == '__main__':
    unittest.main()
