"""
状态定义模块

定义了面试流程中的各个状态及其行为。
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List


class BaseState(ABC):
    """
    状态基类，定义状态的通用接口。
    所有具体状态必须继承此类并实现其抽象方法。
    """
    
    def __init__(self, context=None):
        """
        初始化状态
        
        Args:
            context: 状态上下文，用于状态转换
        """
        self.context = context
    
    @abstractmethod
    def enter(self, **kwargs) -> None:
        """
        进入状态时执行的操作
        
        Args:
            **kwargs: 可选参数
        """
        pass
    
    @abstractmethod
    def exit(self) -> Dict[str, Any]:
        """
        退出状态时执行的操作
        
        Returns:
            Dict[str, Any]: 需要传递给下一个状态的数据
        """
        pass
    
    @abstractmethod
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        """
        处理用户输入
        
        Args:
            user_input: 用户输入内容
            
        Returns:
            Dict[str, Any]: 处理结果
        """
        pass
    
    def should_transition(self, user_input: str) -> bool:
        """
        判断是否应该转换到下一个状态
        
        Args:
            user_input: 用户输入内容
            
        Returns:
            bool: 是否应该转换状态
        """
        return False
    
    def get_next_state(self) -> Optional[str]:
        """
        获取下一个状态的类型
        
        Returns:
            Optional[str]: 下一个状态的类型名称，如果没有下一个状态则返回None
        """
        return None
    
    def to_dict(self) -> Dict[str, Any]:
        """
        将状态序列化为字典，用于持久化存储
        
        Returns:
            Dict[str, Any]: 状态的序列化数据
        """
        return {
            "state_type": self.__class__.__name__
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any], context=None):
        """
        从字典数据恢复状态
        
        Args:
            data: 序列化的状态数据
            context: 状态上下文
            
        Returns:
            BaseState: 恢复的状态实例
        """
        return cls(context)


class ProblemClarificationState(BaseState):
    """题意确认状态：在此状态下，系统帮助用户理解题目要求"""
    
    def enter(self, **kwargs) -> None:
        # 初始化题目信息
        self.problem_data = kwargs.get('problem_data', {})
        # 记录已经澄清的要点
        self.clarified_points = set()
        # 记录用户提出的问题
        self.user_questions = []
        
    def exit(self) -> Dict[str, Any]:
        # 返回澄清后的题目信息
        return {
            "problem_data": self.problem_data,
            "clarified_points": list(self.clarified_points)
        }
    
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        # 分析用户输入，判断是否是题目澄清相关
        # 更新澄清要点列表
        self.user_questions.append(user_input)
        
        # 这里应该实现实际的澄清问题生成逻辑
        # 示例返回结构
        return {
            "response_type": "clarification",
            "message": "这是题意澄清的回应"
        }
    
    def should_transition(self, user_input: str) -> bool:
        # 判断是否已经完成题意澄清
        # 例如：检查所有关键要点是否已澄清，或用户是否表示理解
        return "开始思考解法" in user_input or len(self.clarified_points) >= 3
    
    def get_next_state(self) -> str:
        return "ApproachDescriptionState"


class ApproachDescriptionState(BaseState):
    """思路口述状态：用户描述解题思路，系统给予引导"""
    
    def enter(self, **kwargs) -> None:
        # 初始化从上一状态传来的数据
        self.problem_data = kwargs.get('problem_data', {})
        # 记录用户的思路描述
        self.user_approaches = []
        # 提示层级
        self.hint_level = 0
        
    def exit(self) -> Dict[str, Any]:
        return {
            "problem_data": self.problem_data,
            "user_approaches": self.user_approaches,
            "final_approach": self.user_approaches[-1] if self.user_approaches else None
        }
    
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        # 分析用户的思路描述
        self.user_approaches.append(user_input)
        
        # 根据用户思路提供适当的引导
        # 这里应该实现实际的思路引导逻辑
        return {
            "response_type": "approach_feedback",
            "message": "这是对思路的反馈"
        }
    
    def should_transition(self, user_input: str) -> bool:
        # 判断用户是否已经阐述了完整的解题思路
        return "开始分析复杂度" in user_input or "接下来分析复杂度" in user_input
    
    def get_next_state(self) -> str:
        return "ComplexityAnalysisState"


# 完成 ComplexityAnalysisState 类
class ComplexityAnalysisState(BaseState):
    """复杂度分析状态：用户分析算法的时间和空间复杂度"""
    
    def enter(self, **kwargs) -> None:
        self.problem_data = kwargs.get('problem_data', {})
        self.approach = kwargs.get('final_approach', "")
        self.complexity_analysis = None
        
    def exit(self) -> Dict[str, Any]:
        return {
            "problem_data": self.problem_data,
            "approach": self.approach,
            "complexity_analysis": self.complexity_analysis
        }
    
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        self.complexity_analysis = user_input
        
        # 实现复杂度分析评估逻辑
        return {
            "response_type": "complexity_feedback",
            "message": "这是对复杂度分析的反馈"
        }
    
    def should_transition(self, user_input: str) -> bool:
        return "开始实现代码" in user_input or "接下来写代码" in user_input
    
    def get_next_state(self) -> str:
        return "ImplementationState"


class ImplementationState(BaseState):
    """代码实现状态：用户实现解题代码"""
    
    def enter(self, **kwargs) -> None:
        self.problem_data = kwargs.get('problem_data', {})
        self.approach = kwargs.get('approach', "")
        self.complexity_analysis = kwargs.get('complexity_analysis', "")
        self.implementation = None
        
    def exit(self) -> Dict[str, Any]:
        return {
            "problem_data": self.problem_data,
            "approach": self.approach,
            "complexity_analysis": self.complexity_analysis,
            "implementation": self.implementation
        }
    
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        self.implementation = user_input
        
        # 实现代码评审逻辑
        return {
            "response_type": "implementation_feedback",
            "message": "这是对代码实现的反馈"
        }
    
    def should_transition(self, user_input: str) -> bool:
        return "检查边界条件" in user_input or "考虑边界情况" in user_input
    
    def get_next_state(self) -> str:
        return "EdgeCaseTestingState"


class EdgeCaseTestingState(BaseState):
    """边界条件检查状态：用户分析代码的边界条件"""
    
    def enter(self, **kwargs) -> None:
        self.problem_data = kwargs.get('problem_data', {})
        self.approach = kwargs.get('approach', "")
        self.complexity_analysis = kwargs.get('complexity_analysis', "")
        self.implementation = kwargs.get('implementation', "")
        self.edge_cases = []
        
    def exit(self) -> Dict[str, Any]:
        return {
            "problem_data": self.problem_data,
            "approach": self.approach,
            "complexity_analysis": self.complexity_analysis,
            "implementation": self.implementation,
            "edge_cases": self.edge_cases
        }
    
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        self.edge_cases.append(user_input)
        
        # 实现边界条件评估逻辑
        return {
            "response_type": "edge_case_feedback",
            "message": "这是对边界条件分析的反馈"
        }
    
    def should_transition(self, user_input: str) -> bool:
        return "可能的追问" in user_input or "进入追问环节" in user_input
    
    def get_next_state(self) -> str:
        return "FollowUpState"


class FollowUpState(BaseState):
    """追问状态：系统提出进阶问题，用户回答"""
    
    def enter(self, **kwargs) -> None:
        self.problem_data = kwargs.get('problem_data', {})
        self.approach = kwargs.get('approach', "")
        self.complexity_analysis = kwargs.get('complexity_analysis', "")
        self.implementation = kwargs.get('implementation', "")
        self.edge_cases = kwargs.get('edge_cases', [])
        self.follow_up_questions = []
        self.follow_up_answers = []
        
    def exit(self) -> Dict[str, Any]:
        return {
            "problem_data": self.problem_data,
            "approach": self.approach,
            "complexity_analysis": self.complexity_analysis,
            "implementation": self.implementation,
            "edge_cases": self.edge_cases,
            "follow_up_qa": list(zip(self.follow_up_questions, self.follow_up_answers))
        }
    
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        if len(self.follow_up_questions) > len(self.follow_up_answers):
            # 用户回答了一个追问
            self.follow_up_answers.append(user_input)
        else:
            # 系统需要生成一个新的追问
            self.follow_up_questions.append("如何优化你的解法？")
        
        # 实现追问回答评估逻辑
        return {
            "response_type": "follow_up_feedback",
            "message": "这是对追问回答的反馈" if self.follow_up_answers else "这是一个追问问题"
        }
    
    def should_transition(self, user_input: str) -> bool:
        # 当回答了足够的追问或用户请求总结时转换到总结状态
        return "开始总结" in user_input or len(self.follow_up_answers) >= 3
    
    def get_next_state(self) -> str:
        return "SummaryState"


class SummaryState(BaseState):
    """总结状态：总结解题过程和知识点"""
    
    def enter(self, **kwargs) -> None:
        self.problem_data = kwargs.get('problem_data', {})
        self.approach = kwargs.get('approach', "")
        self.complexity_analysis = kwargs.get('complexity_analysis', "")
        self.implementation = kwargs.get('implementation', "")
        self.edge_cases = kwargs.get('edge_cases', [])
        self.follow_up_qa = kwargs.get('follow_up_qa', [])
        self.summary = None
        
    def exit(self) -> Dict[str, Any]:
        return {
            "problem_data": self.problem_data,
            "approach": self.approach,
            "complexity_analysis": self.complexity_analysis,
            "implementation": self.implementation,
            "edge_cases": self.edge_cases,
            "follow_up_qa": self.follow_up_qa,
            "summary": self.summary
        }
    
    def handle_input(self, user_input: str) -> Dict[str, Any]:
        # 在这个状态下，用户输入可能是对总结的反馈
        if not self.summary:
            # 如果还没有生成总结，则生成一个
            self.summary = self._generate_summary()
            
            return {
                "response_type": "summary",
                "message": self.summary
            }
        else:
            # 用户对总结的反馈
            return {
                "response_type": "summary_feedback",
                "message": "感谢您的反馈，面试环节已完成"
            }
    
    def _generate_summary(self) -> str:
        """生成总结内容"""
        # 这里应该实现实际的总结生成逻辑
        return "这是对解题过程的总结，包括使用的算法、复杂度分析和关键知识点。"
    
    def should_transition(self, user_input: str) -> bool:
        # 这是最后一个状态，不再转换
        return False
    
    def get_next_state(self) -> Optional[str]:
        # 没有下一个状态
        return None
