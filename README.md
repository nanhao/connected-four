# 四子棋游戏 (Connect Four)

一个使用 Python + Tkinter 实现的双人四子棋游戏。

## 命令速查

### 运行游戏
```bash
python source/gui/main_window.py
```

### 运行测试
```bash
# 运行所有测试
python -m pytest tests/ -v

# 运行主流程测试
python -m pytest tests/primary/ -v

# 运行边缘测试
python -m pytest tests/edge/ -v

# 运行特定测试文件
python -m pytest tests/primary/test_board.py -v
python -m pytest tests/primary/test_game.py -v
```

### 项目结构
```
source/
├── game/           # 游戏逻辑包
│   ├── player.py   # 玩家常量
│   ├── board.py    # 棋盘逻辑
│   └── game.py     # 游戏控制
└── gui/            # 界面包
    └── main_window.py

tests/
├── primary/        # 主流程测试
└── edge/           # 边缘测试
```

## 游戏规则

1. 两名玩家轮流在 7 列 6 行的棋盘上落子
2. 棋子会落在选择列的最下方空位（重力效果）
3. 先将四子连成一线（横、竖、斜）者获胜
4. 棋盘满时无获胜者为平局

## 操作说明

- 点击列按钮（1-7）在对应列落子
- 红色棋子 = 玩家 1
- 黄色棋子 = 玩家 2
