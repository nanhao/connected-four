"""
音效管理模块

提供游戏音效播放功能，支持后台线程播放避免阻塞 GUI。
"""

import winsound
import threading


class SoundManager:
    """
    音效管理器
    
    管理游戏中的各种音效，在后台线程播放以避免阻塞 GUI。
    
    支持的音效类型：
    - start: 启动音效
    - drop: 落子音效
    - win: 获胜音效
    - draw: 平局音效
    - error: 错误音效
    """
    
    def __init__(self):
        """初始化音效管理器"""
        pass
    
    def play(self, sound_type: str):
        """
        播放指定类型的音效
        
        在后台线程中播放，不会阻塞 GUI 主线程。
        
        Args:
            sound_type: 音效类型 ('start', 'drop', 'win', 'draw', 'error')
        """
        threading.Thread(
            target=self._play_sound,
            args=(sound_type,),
            daemon=True
        ).start()
    
    def _play_sound(self, sound_type: str):
        """
        实际播放音效（内部方法）
        
        Args:
            sound_type: 音效类型
        """
        try:
            if sound_type == 'start':
                # 启动音效：欢快旋律 C-E-G
                winsound.Beep(523, 100)  # C5
                winsound.Beep(659, 100)  # E5
                winsound.Beep(784, 100)  # G5
                
            elif sound_type == 'drop':
                # 落子音效：清脆音
                winsound.Beep(800, 80)
                
            elif sound_type == 'win':
                # 获胜音效：胜利旋律 C-E-G-C
                winsound.Beep(523, 150)  # C5
                winsound.Beep(659, 150)  # E5
                winsound.Beep(784, 150)  # G5
                winsound.Beep(1047, 300) # C6
                
            elif sound_type == 'draw':
                # 平局音效：平淡音
                winsound.Beep(400, 200)
                winsound.Beep(350, 200)
                
            elif sound_type == 'error':
                # 错误音效：提示音
                winsound.Beep(300, 150)
                
        except Exception:
            # 音效播放失败时静默处理
            pass
