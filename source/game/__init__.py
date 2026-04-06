"""
Game package - 四子棋游戏逻辑

此包包含四子棋游戏的核心逻辑，不依赖任何 GUI 库。
"""

from .player import Player
from .board import Board
from .game import Game
from .game_controller import GameController

__all__ = ['Player', 'Board', 'Game', 'GameController']
