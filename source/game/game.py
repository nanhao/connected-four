"""
游戏控制模块

实现四子棋的游戏流程控制，管理玩家回合和游戏状态。
"""

from .board import Board
from .player import Player


class Game:
    """
    四子棋游戏控制类
    
    管理游戏流程，包括玩家回合、落子、获胜检测等。
    
    Attributes:
        _board: 棋盘实例
        _current_player: 当前玩家
        _game_over: 游戏是否结束
        _winner: 获胜者（None 表示无获胜者）
    """
    
    def __init__(self):
        """
        初始化游戏
        
        创建新棋盘，玩家1先手，游戏状态为进行中。
        """
        self._board = Board()
        self._current_player = Player.ONE
        self._game_over = False
        self._winner = None
    
    def drop_piece(self, col: int) -> tuple[bool, int]:
        """
        当前玩家落子
        
        在指定列落子，如果成功则切换玩家并检查游戏结束。
        
        Args:
            col: 列索引，范围 0-6
        
        Returns:
            元组 (是否成功, 落子的行索引)
            - 成功时：返回 (True, 行号)
            - 失败时：返回 (False, -1)
        """
        # 如果游戏已结束，不能再落子
        if self._game_over:
            return False, -1
        
        # 尝试落子
        row = self._board.drop_piece(col, self._current_player)
        
        if row == -1:
            # 落子失败（列满或无效列）
            return False, -1
        
        # 检查是否获胜
        if self._board.check_win(row, col):
            self._game_over = True
            self._winner = self._current_player
        # 检查是否平局
        elif self._board.is_full():
            self._game_over = True
            self._winner = None
        else:
            # 游戏继续，切换玩家
            self.switch_player()
        
        return True, row
    
    def get_current_player(self) -> int:
        """
        获取当前玩家
        
        Returns:
            当前玩家标识（Player.ONE 或 Player.TWO）
        """
        return self._current_player
    
    def switch_player(self):
        """
        切换当前玩家
        
        玩家1 -> 玩家2，玩家2 -> 玩家1
        """
        if self._current_player == Player.ONE:
            self._current_player = Player.TWO
        else:
            self._current_player = Player.ONE
    
    def is_game_over(self) -> bool:
        """
        检查游戏是否结束
        
        Returns:
            游戏结束返回 True，否则返回 False
        """
        return self._game_over
    
    def is_draw(self) -> bool:
        """
        检查是否平局
        
        Returns:
            平局（棋盘满且无获胜者）返回 True，否则返回 False
        """
        return self._game_over and self._winner is None
    
    def get_winner(self) -> int | None:
        """
        获取获胜者
        
        Returns:
            Player.ONE 或 Player.TWO 表示获胜者
            None 表示无获胜者（游戏进行中或平局）
        """
        return self._winner
    
    def get_board(self) -> Board:
        """
        获取棋盘对象
        
        Returns:
            棋盘实例（可用于查询状态，但不建议直接修改）
        """
        return self._board
    
    def reset(self):
        """
        重置游戏
        
        重置棋盘，玩家1先手，游戏状态重置为进行中。
        """
        self._board.reset()
        self._current_player = Player.ONE
        self._game_over = False
        self._winner = None
