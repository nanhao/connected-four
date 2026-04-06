"""
GUI 常量模块

定义可爱风格 GUI 的所有常量：尺寸、颜色、emoji 等。
"""

# 界面尺寸常量
CELL_SIZE = 70              # 格子大小（像素，增大以容纳 emoji）
BOARD_PADDING = 25          # 棋盘边距
ANIMATION_DURATION = 300    # 动画时长（毫秒）
ANIMATION_STEPS = 10        # 动画步数

# 颜色常量（森林风格）
COLOR_BG = "#E8F5E9"            # 背景淡薄荷绿
COLOR_BOARD = "#81C784"         # 棋盘草绿色
COLOR_BUTTON = "#4CAF50"        # 按钮森林绿
COLOR_BUTTON_ACTIVE = "#66BB6A" # 按钮激活色（浅绿）
COLOR_BUTTON_TEXT = "#FFFFFF"   # 按钮文字白色
COLOR_TEXT = "#1B5E20"          # 文字深绿色
COLOR_STATUS_BG = "#C8E6C9"     # 状态栏背景（淡绿）
COLOR_CELL_BG = "#FFF8E1"       # 格子背景浅米色
COLOR_CELL_OUTLINE = "#4CAF50"  # 格子边框色（森林绿）

# 棋子背景色（区分双方）
COLOR_PIECE_P1 = "#FFB74D"      # 玩家1背景：暖橙色（小狐狸风格）
COLOR_PIECE_P2 = "#A1887F"      # 玩家2背景：暖棕色（小熊风格）
COLOR_PIECE_EMPTY = "#FFF8E1"   # 空位背景：浅米色

# Emoji 常量
EMOJI_PLAYER1 = "🐱"        # 玩家1：猫咪
EMOJI_PLAYER2 = "🐶"        # 玩家2：狗狗
EMOJI_EMPTY = "⬜"          # 空位
EMOJI_ARROW = "⬇️"          # 箭头
EMOJI_SPARKLE = "✨"        # 闪烁
EMOJI_TROPHY = "🏆"         # 奖杯
EMOJI_HANDSHAKE = "🤝"      # 握手

# 字体常量
FONT_TITLE = ("Comic Sans MS", 20, "bold")
FONT_STATUS = ("Comic Sans MS", 14, "bold")
FONT_BUTTON = ("Comic Sans MS", 10, "bold")
FONT_HELP = ("Comic Sans MS", 12)
FONT_EMOJI = ("Segoe UI Emoji", 32)
FONT_EMOJI_SMALL = ("Segoe UI Emoji", 24)

# 窗口标题
WINDOW_TITLE = "🎀 可爱四子棋 🎀"
GAME_TITLE = "🎮 可爱四子棋 🎮"
