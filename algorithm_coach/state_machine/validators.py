"""
状态转换验证模块

验证状态转换的有效性，防止非法转换。
"""

from typing import Dict, List, Set, Tuple


class TransitionValidator:
    """
    状态转换验证器，用于验证状态转换是否合法。
    """
    
    def __init__(self):
        """初始化转换验证器"""
        # 允许的转换，格式为 {source_state: {target_state1, target_state2, ...}}
        self.allowed_transitions = {}
        
        # 转换的前置条件，格式为 {(source_state, target_state): [condition1, condition2, ...]}
        self.preconditions = {}
    
    def add_allowed_transition(self, source_state: str, target_state: str) -> None:
        """
        添加允许的转换
        
        Args:
            source_state: 源状态
            target_state: 目标状态
        """
        if source_state not in self.allowed_transitions:
            self.allowed_transitions[source_state] = set()
        
        self.allowed_transitions[source_state].add(target_state)
    
    def add_precondition(self, source_state: str, target_state: str, condition: str) -> None:
        """
        添加转换前置条件
        
        Args:
            source_state: 源状态
            target_state: 目标状态
            condition: 前置条件
        """
        transition_key = (source_state, target_state)
        
        if transition_key not in self.preconditions:
            self.preconditions[transition_key] = []
        
        self.preconditions[transition_key].append(condition)
    
    def is_transition_allowed(self, source_state: str, target_state: str) -> bool:
        """
        检查转换是否允许
        
        Args:
            source_state: 源状态
            target_state: 目标状态
            
        Returns:
            bool: 转换是否允许
        """
        # 检查源状态是否存在于允许的转换中
        if source_state not in self.allowed_transitions:
            return False
        
        # 检查目标状态是否是允许的目标状态
        return target_state in self.allowed_transitions[source_state]
    
    def check_preconditions(self, source_state: str, target_state: str, context: Dict) -> Tuple[bool, List[str]]:
        """
        检查前置条件
        
        Args:
            source_state: 源状态
            target_state: 目标状态
            context: 上下文数据
            
        Returns:
            Tuple[bool, List[str]]: (是否满足所有前置条件, 未满足的前置条件列表)
        """
        transition_key = (source_state, target_state)
        
        # 如果没有设置前置条件，则认为满足
        if transition_key not in self.preconditions:
            return True, []
        
        # 检查每个前置条件
        failed_conditions = []
        for condition in self.preconditions[transition_key]:
            # 这里应该根据实际情况实现前置条件的检查逻辑
            # 简单示例：检查上下文中是否存在特定键
            if isinstance(condition, str) and condition.startswith("has_key:"):
                key = condition[8:]  # 提取键名
                if key not in context:
                    failed_conditions.append(condition)
        
        # 返回是否满足所有前置条件以及未满足的前置条件列表
        return len(failed_conditions) == 0, failed_conditions
    
    def validate_transition(self, source_state: str, target_state: str, context: Dict) -> Tuple[bool, str]:
        """
        验证状态转换
        
        Args:
            source_state: 源状态
            target_state: 目标状态
            context: 上下文数据
            
        Returns:
            Tuple[bool, str]: (转换是否有效, 错误信息)
        """
        # 检查转换是否允许
        if not self.is_transition_allowed(source_state, target_state):
            return False, f"不允许从 {source_state} 转换到 {target_state}"
        
        # 检查前置条件
        preconditions_satisfied, failed_conditions = self.check_preconditions(source_state, target_state, context)
        if not preconditions_satisfied:
            return False, f"前置条件未满足: {', '.join(failed_conditions)}"
        
        return True, ""
    
    def get_next_allowed_states(self, current_state: str) -> Set[str]:
        """
        获取当前状态允许转换到的下一个状态列表
        
        Args:
            current_state: 当前状态
            
        Returns:
            Set[str]: 允许的下一个状态集合
        """
        if current_state in self.allowed_transitions:
            return self.allowed_transitions[current_state]
        return set()
