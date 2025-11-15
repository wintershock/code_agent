"""
状态转换规则模块

定义状态转换的条件和规则。
"""

from typing import Dict, Any, List, Callable, Optional
import re


class ConditionEvaluator:
    """
    条件评估器，用于评估状态转换条件。
    """
    
    def __init__(self):
        """初始化条件评估器"""
        self.keyword_matchers = {}
        self.pattern_matchers = {}
        self.custom_evaluators = {}
    
    def add_keyword_matcher(self, condition_name: str, keywords: List[str], case_sensitive: bool = False) -> None:
        """
        添加关键词匹配器
        
        Args:
            condition_name: 条件名称
            keywords: 关键词列表
            case_sensitive: 是否区分大小写
        """
        self.keyword_matchers[condition_name] = {
            "keywords": keywords,
            "case_sensitive": case_sensitive
        }
    
    def add_pattern_matcher(self, condition_name: str, pattern: str, flags: int = 0) -> None:
        """
        添加正则表达式匹配器
        
        Args:
            condition_name: 条件名称
            pattern: 正则表达式模式
            flags: 正则表达式标志
        """
        self.pattern_matchers[condition_name] = re.compile(pattern, flags)
    
    def add_custom_evaluator(self, condition_name: str, evaluator: Callable[[str, Dict[str, Any]], bool]) -> None:
        """
        添加自定义评估器
        
        Args:
            condition_name: 条件名称
            evaluator: 评估函数，接受用户输入和上下文，返回布尔值
        """
        self.custom_evaluators[condition_name] = evaluator
    
    def evaluate(self, condition_name: str, user_input: str, context: Dict[str, Any] = None) -> bool:
        """
        评估条件
        
        Args:
            condition_name: 条件名称
            user_input: 用户输入
            context: 评估上下文
            
        Returns:
            bool: 条件是否满足
        """
        if context is None:
            context = {}
        
        # 检查关键词匹配器
        if condition_name in self.keyword_matchers:
            matcher = self.keyword_matchers[condition_name]
            text = user_input if matcher["case_sensitive"] else user_input.lower()
            keywords = matcher["keywords"]
            if not matcher["case_sensitive"]:
                keywords = [k.lower() for k in keywords]
            
            return any(keyword in text for keyword in keywords)
        
        # 检查正则表达式匹配器
        if condition_name in self.pattern_matchers:
            pattern = self.pattern_matchers[condition_name]
            return bool(pattern.search(user_input))
        
        # 检查自定义评估器
        if condition_name in self.custom_evaluators:
            evaluator = self.custom_evaluators[condition_name]
            return evaluator(user_input, context)
        
        # 未找到匹配的条件评估器
        return False


class TransitionRule:
    """
    状态转换规则，定义何时从一个状态转换到另一个状态。
    """
    
    def __init__(self, source_state: str, target_state: str):
        """
        初始化转换规则
        
        Args:
            source_state: 源状态
            target_state: 目标状态
        """
        self.source_state = source_state
        self.target_state = target_state
        self.conditions = []  # 条件列表，所有条件都满足时触发转换
    
    def add_condition(self, condition_name: str, condition_args: Dict[str, Any] = None) -> 'TransitionRule':
        """
        添加条件
        
        Args:
            condition_name: 条件名称
            condition_args: 条件参数
            
        Returns:
            TransitionRule: 返回自身，支持链式调用
        """
        if condition_args is None:
            condition_args = {}
        
        self.conditions.append({
            "name": condition_name,
            "args": condition_args
        })
        
        return self
    
    def evaluate(self, evaluator: ConditionEvaluator, user_input: str, context: Dict[str, Any] = None) -> bool:
        """
        评估规则
        
        Args:
            evaluator: 条件评估器
            user_input: 用户输入
            context: 评估上下文
            
        Returns:
            bool: 规则是否满足
        """
        if not self.conditions:
            return True  # 没有条件时总是满足
        
        # 所有条件都必须满足
        return all(
            evaluator.evaluate(condition["name"], user_input, {**(context or {}), **condition["args"]})
            for condition in self.conditions
        )
