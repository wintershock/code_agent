"""
状态上下文模块

管理状态机的上下文和状态转换。
"""

from typing import Dict, Any, List, Type, Optional
import json
from .states import BaseState


class StateContext:
    """
    状态上下文类，负责管理当前状态和状态转换。
    """
    
    def __init__(self):
        """初始化状态上下文"""
        self.current_state = None
        self.state_history = []
        self.shared_data = {}
        self._state_types = {}  # 用于存储状态类型映射
    
    def register_state_type(self, state_name: str, state_class: Type[BaseState]) -> None:
        """
        注册状态类型
        
        Args:
            state_name: 状态类型名称
            state_class: 状态类
        """
        self._state_types[state_name] = state_class
    
    def transition_to(self, state_type: str, **kwargs) -> None:
        """
        转换到指定状态
        
        Args:
            state_type: 要转换到的状态类型
            **kwargs: 传递给新状态的参数
        
        Raises:
            ValueError: 如果指定的状态类型未注册
        """
        if state_type not in self._state_types:
            raise ValueError(f"未注册的状态类型: {state_type}")
        
        # 如果当前有状态，则执行退出操作并获取状态数据
        exit_data = {}
        if self.current_state:
            exit_data = self.current_state.exit()
            self.state_history.append(self.current_state)
        
        # 创建新状态并设置上下文
        new_state_class = self._state_types[state_type]
        new_state = new_state_class(self)
        
        # 合并退出数据和传入参数
        enter_params = {**exit_data, **kwargs}
        
        # 执行进入操作
        new_state.enter(**enter_params)
        
        # 更新当前状态
        self.current_state = new_state
    
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        """
        处理用户输入
        
        Args:
            user_input: 用户输入内容
            
        Returns:
            Dict[str, Any]: 处理结果
            
        Raises:
            RuntimeError: 如果当前没有活动状态
        """
        if not self.current_state:
            raise RuntimeError("没有活动状态来处理输入")
        
        # 让当前状态处理输入
        result = self.current_state.handle_input(user_input)
        
        # 检查是否需要状态转换
        if self.current_state.should_transition(user_input):
            next_state = self.current_state.get_next_state()
            if next_state:
                self.transition_to(next_state)
        
        return result
    
    def get_current_state_name(self) -> Optional[str]:
        """
        获取当前状态的名称
        
        Returns:
            Optional[str]: 当前状态的类型名称，如果没有当前状态则返回None
        """
        return self.current_state.__class__.__name__ if self.current_state else None
    
    def can_go_back(self) -> bool:
        """
        检查是否可以返回上一个状态
        
        Returns:
            bool: 是否可以返回上一个状态
        """
        return len(self.state_history) > 0
    
    def go_back(self) -> bool:
        """
        返回上一个状态
        
        Returns:
            bool: 是否成功返回上一个状态
        """
        if not self.can_go_back():
            return False
        
        # 退出当前状态
        self.current_state.exit()
        
        # 恢复上一个状态
        self.current_state = self.state_history.pop()
        return True
    
    def set_shared_data(self, key: str, value: Any) -> None:
        """
        设置共享数据
        
        Args:
            key: 数据键
            value: 数据值
        """
        self.shared_data[key] = value
    
    def get_shared_data(self, key: str, default: Any = None) -> Any:
        """
        获取共享数据
        
        Args:
            key: 数据键
            default: 默认值，如果键不存在则返回此值
            
        Returns:
            Any: 数据值或默认值
        """
        return self.shared_data.get(key, default)
    
    def create_snapshot(self) -> Dict[str, Any]:
        """
        创建状态快照，用于持久化
        
        Returns:
            Dict[str, Any]: 状态快照数据
        """
        return {
            "current_state": self.current_state.to_dict() if self.current_state else None,
            "state_history": [state.to_dict() for state in self.state_history],
            "shared_data": self.shared_data
        }
    
    def restore_from_snapshot(self, snapshot: Dict[str, Any]) -> bool:
        """
        从快照恢复状态
        
        Args:
            snapshot: 状态快照数据
            
        Returns:
            bool: 是否成功恢复
        """
        try:
            # 恢复共享数据
            self.shared_data = snapshot.get("shared_data", {})
            
            # 恢复状态历史
            self.state_history = []
            for state_data in snapshot.get("state_history", []):
                state_type = state_data.get("state_type")
                if state_type in self._state_types:
                    state_class = self._state_types[state_type]
                    state = state_class.from_dict(state_data, self)
                    self.state_history.append(state)
            
            # 恢复当前状态
            current_state_data = snapshot.get("current_state")
            if current_state_data:
                state_type = current_state_data.get("state_type")
                if state_type in self._state_types:
                    state_class = self._state_types[state_type]
                    self.current_state = state_class.from_dict(current_state_data, self)
                    return True
            
            return False
        except Exception as e:
            print(f"从快照恢复状态失败: {e}")
            return False
    
    def save_to_file(self, file_path: str) -> bool:
        """
        将状态保存到文件
        
        Args:
            file_path: 文件路径
            
        Returns:
            bool: 是否成功保存
        """
        try:
            snapshot = self.create_snapshot()
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(snapshot, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存状态到文件失败: {e}")
            return False
    
    def load_from_file(self, file_path: str) -> bool:
        """
        从文件加载状态
        
        Args:
            file_path: 文件路径
            
        Returns:
            bool: 是否成功加载
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                snapshot = json.load(f)
            return self.restore_from_snapshot(snapshot)
        except Exception as e:
            print(f"从文件加载状态失败: {e}")
            return False
