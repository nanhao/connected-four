"""
游戏流程控制模块

协调游戏逻辑与界面交互，处理动画与游戏状态的同步。
此模块属于 game 包，负责管理游戏流程控制逻辑。
"""

from .game import Game
from .player import Player
from .board import Board


class GameController:
    """
    游戏流程控制器
    
    协调游戏逻辑与界面交互，管理动画与游戏状态的同步。
    将原本在 GUI 中的流程控制逻辑移到 game 包中。
    
    Attributes:
        _game: 游戏实例
        _animating: 是否正在播放动画
        _pending_move: 待执行的落子（动画完成后执行）
    """
    
    def __init__(self):
        """
        初始化游戏控制器
        
        创建新的游戏实例，初始化动画状态。
        """
        self._game = Game()
        self._animating = False
        self._pending_move = None
    
    def can_make_move(self) -> bool:
        """
        检查是否可以落子
        
        Returns:
            如果游戏未结束且未在动画中，返回 True
        """
        return not self._animating and not self._game.is_game_over()
    
    def validate_move(self, col: int) -> tuple[bool, int]:
        """
        验证落子是否可行（不实际执行）
        
        用于动画播放前验证，如果可行返回目标行。
        
        Args:
            col: 列索引
        
        Returns:
            (是否可行, 目标行)
            - 可行时返回 (True, 行号)
            - 不可行时返回 (False, -1)
        """
        if self._game.is_game_over():
            return False, -1
        
        # 临时落子验证
        board = self._game.get_board()
        player = self._game.get_current_player()
        row = board.drop_piece(col, player)
        
        if row == -1:
            return False, -1
        
        # 撤销临时落子
        board._grid[row][col] = Player.EMPTY
        return True, row
    
    def start_animation(self):
        """
        开始动画
        
        标记动画状态为进行中。
        """
        self._animating = True
    
    def end_animation(self):
        """
        结束动画
        
        标记动画状态为结束。
        """
        self._animating = False
    
    def is_animating(self) -> bool:
        """
        检查是否正在动画
        
        Returns:
            如果正在动画返回 True
        """
        return self._animating
    
    def execute_move(self, col: int) -> tuple[bool, int, bool]:
        """
        执行落子（动画完成后调用）
        
        Args:
            col: 列索引
        
        Returns:
            (是否成功, 落子行, 游戏是否结束)
        """
        success, row = self._game.drop_piece(col)
        
        if not success:
            return False, -1, False
        
        game_over = self._game.is_game_over()
        return True, row, game_over
    
    def get_current_player(self) -> int:
        """
        获取当前玩家
        
        Returns:
            当前玩家标识
        """
        return self._game.get_current_player()
    
    def get_game(self) -> Game:
        """
        获取游戏实例
        
        Returns:
            游戏实例
        """
        return self._game
    
    def is_game_over(self) -> bool:
        """
        检查游戏是否结束
        
        Returns:
            游戏结束返回 True
        """
        return self._game.is_game_over()
    
    def get_winner(self) -> int | None:
        """
        获取获胜者
        
        Returns:
            获胜者标识或 None
        """
        return self._game.get_winner()
    
    def is_draw(self) -> bool:
        """
        检查是否平局
        
        Returns:
            平局返回 True
        """
        return self._game.is_draw()
    
    def reset(self):
        """
        重置游戏
        """
        self._game.reset()
        self._animating = False
        self._pending_move = None
