"""
可爱按钮组件模块

提供创建可爱风格圆角按钮的功能。
"""

import tkinter as tk
from .constants import (
    COLOR_BUTTON, COLOR_BUTTON_ACTIVE, COLOR_BUTTON_TEXT, FONT_BUTTON
)


class CuteButton:
    """
    可爱风格按钮创建器
    
    提供静态方法创建统一风格的可爱按钮。
    """
    
    @staticmethod
    def create(parent, text, command, **kwargs) -> tk.Button:
        """
        创建可爱风格的圆角按钮
        
        Args:
            parent: 父组件
            text: 按钮文本
            command: 点击回调函数
            **kwargs: 其他 tk.Button 参数
        
        Returns:
            配置好的按钮组件
        """
        # 默认样式
        defaults = {
            'font': FONT_BUTTON,
            'width': 4,
            'height': 2,
            'bg': COLOR_BUTTON,
            'fg': COLOR_BUTTON_TEXT,
            'activebackground': COLOR_BUTTON_ACTIVE,
            'activeforeground': "white",
            'relief': tk.RAISED,
            'bd': 3,
            'highlightthickness': 0,
            'cursor': "hand2"
        }
        
        # 合并用户传入的参数
        defaults.update(kwargs)
        defaults['text'] = text
        defaults['command'] = command
        
        return tk.Button(parent, **defaults)
