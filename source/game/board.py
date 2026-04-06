"""
棋盘模块

实现四子棋的棋盘逻辑，包括落子、获胜检测等功能。
"""

from .player import Player


class Board:
    """
    四子棋棋盘类
    
    管理 6 行 x 7 列的棋盘状态，提供落子、获胜检测等功能。
    
    Attributes:
        ROWS: 行数（6）
        COLS: 列数（7）
    """
    
    # 棋盘尺寸常量
    ROWS = 6
    COLS = 7
    
    def __init__(self):
        """
        初始化棋盘
        
        创建一个 6x7 的二维列表，所有格子初始化为 EMPTY。
        """
        # 使用列表推导式创建 6x7 的棋盘，所有格子为空
        self._grid = [[Player.EMPTY for _ in range(self.COLS)] 
                      for _ in range(self.ROWS)]
    
    def drop_piece(self, col: int, player: int) -> int:
        """
        在指定列落子
        
        棋子会落在该列最下方的空位（重力效果）。
        
        Args:
            col: 列索引，范围 0-6
            player: 玩家标识（Player.ONE 或 Player.TWO）
        
        Returns:
            落子的行索引（0-5），如果列已满或索引无效返回 -1
        """
        # 检查列索引是否有效
        if col < 0 or col >= self.COLS:
            return -1
        
        # 从底部向上查找第一个空位
        for row in range(self.ROWS):
            if self._grid[row][col] == Player.EMPTY:
                self._grid[row][col] = player
                return row
        
        # 列已满
        return -1
    
    def get_cell(self, row: int, col: int) -> int:
        """
        获取指定位置的棋子
        
        Args:
            row: 行索引，范围 0-5
            col: 列索引，范围 0-6
        
        Returns:
            该位置的棋子（Player.EMPTY, Player.ONE, 或 Player.TWO）
            如果索引越界返回 EMPTY
        """
        # 检查索引是否有效
        if row < 0 or row >= self.ROWS or col < 0 or col >= self.COLS:
            return Player.EMPTY
        
        return self._grid[row][col]
    
    def is_full(self) -> bool:
        """
        检查棋盘是否已满
        
        Returns:
            如果所有列都满返回 True，否则返回 False
        """
        # 检查顶行（第 ROWS-1 行）是否全部非空
        for col in range(self.COLS):
            if self._grid[self.ROWS - 1][col] == Player.EMPTY:
                return False
        return True
    
    def get_valid_columns(self) -> list[int]:
        """
        获取可以落子的列列表
        
        Returns:
            可以落子的列索引列表（按升序排列）
        """
        valid_cols = []
        for col in range(self.COLS):
            # 检查该列顶行是否为空
            if self._grid[self.ROWS - 1][col] == Player.EMPTY:
                valid_cols.append(col)
        return valid_cols
    
    def check_win(self, row: int, col: int) -> bool:
        """
        检查指定位置是否形成四连
        
        检查四个方向：横向、纵向、两对角线。
        
        Args:
            row: 行索引（刚落子的位置）
            col: 列索引（刚落子的位置）
        
        Returns:
            如果形成四连返回 True，否则返回 False
        """
        # 获取该位置的玩家
        player = self.get_cell(row, col)
        if player == Player.EMPTY:
            return False
        
        # 四个检查方向：(行增量, 列增量)
        directions = [
            (0, 1),   # 横向（左右）
            (1, 0),   # 纵向（上下）
            (1, 1),   # 对角线（右下）
            (1, -1)   # 对角线（左下）
        ]
        
        for dr, dc in directions:
            count = 1  # 包括当前棋子
            
            # 正向检查
            r, c = row + dr, col + dc
            while 0 <= r < self.ROWS and 0 <= c < self.COLS:
                if self._grid[r][c] == player:
                    count += 1
                    r += dr
                    c += dc
                else:
                    break
            
            # 反向检查
            r, c = row - dr, col - dc
            while 0 <= r < self.ROWS and 0 <= c < self.COLS:
                if self._grid[r][c] == player:
                    count += 1
                    r -= dr
                    c -= dc
                else:
                    break
            
            # 如果形成四连或更多
            if count >= 4:
                return True
        
        return False
    
    def reset(self):
        """
        重置棋盘
        
        将所有格子重置为 EMPTY。
        """
        for row in range(self.ROWS):
            for col in range(self.COLS):
                self._grid[row][col] = Player.EMPTY
