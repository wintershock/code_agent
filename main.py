"""
算法面试教练系统主入口

这个文件是系统的主入口，展示了如何初始化和使用状态机框架。
"""

import sys
import os

# 添加项目根目录到 Python 路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from algorithm_coach.state_machine import StateContext, BaseState, TransitionRule, ConditionEvaluator, TransitionValidator
from algorithm_coach.state_machine.states import (
    ProblemClarificationState, 
    ApproachDescriptionState,
    ComplexityAnalysisState,
    ImplementationState,
    EdgeCaseTestingState,
    FollowUpState,
    SummaryState
)

def setup_state_machine():
    """
    设置和配置状态机
    
    Returns:
        StateContext: 配置好的状态上下文
    """
    # 创建状态上下文
    context = StateContext()
    
    # 注册状态类型
    context.register_state_type("ProblemClarificationState", ProblemClarificationState)
    context.register_state_type("ApproachDescriptionState", ApproachDescriptionState)
    context.register_state_type("ComplexityAnalysisState", ComplexityAnalysisState)
    context.register_state_type("ImplementationState", ImplementationState)
    context.register_state_type("EdgeCaseTestingState", EdgeCaseTestingState)
    context.register_state_type("FollowUpState", FollowUpState)
    context.register_state_type("SummaryState", SummaryState)
    
    # 设置初始共享数据
    context.set_shared_data("session_id", "test_session_001")
    context.set_shared_data("user_id", "test_user_001")
    
    # 转换到初始状态
    context.transition_to("ProblemClarificationState", problem_data={
        "title": "两数之和",
        "description": "给定一个整数数组 nums 和一个目标值 target，请你在该数组中找出和为目标值的那两个整数，并返回他们的数组下标。",
        "constraints": ["你可以假设每种输入只会对应一个答案。", "你不能重复利用这个数组中同样的元素。"]
    })
    
    return context


def demo_interaction(context: StateContext):
    """
    演示与状态机的交互
    
    Args:
        context: 状态上下文
    """
    print("\n===== 算法面试教练系统演示 =====\n")
    
    # 显示当前状态
    print(f"当前状态: {context.get_current_state_name()}")
    
    # 模拟用户输入和状态转换
    inputs = [
        "这道题是要我找到数组中两个加起来等于target的数字的索引吗？",
        "我理解了。我准备开始思考解法了。",
        "我的思路是使用哈希表。遍历数组，对于每个元素，检查目标值减去当前元素的结果是否在哈希表中。如果在，则找到解；否则，将当前元素加入哈希表。",
        "接下来分析复杂度。时间复杂度是O(n)，因为我们只需要遍历数组一次。空间复杂度也是O(n)，因为哈希表可能需要存储所有元素。",
        "现在开始实现代码。"
    ]
    
    for i, user_input in enumerate(inputs):
        print(f"\n用户输入: {user_input}")
        
        # 处理输入
        result = context.handle_input(user_input)
        
        # 显示结果
        print(f"系统响应: {result.get('message', '无响应')}")
        
        # 显示当前状态
        print(f"当前状态: {context.get_current_state_name()}")


if __name__ == "__main__":
    # 解决中文编码问题
    import sys
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    # 设置状态机
    context = setup_state_machine()
    
    # 演示交互
    demo_interaction(context)
    
    # 保存状态快照示例
    context.save_to_file("session_state.json")
    print("\n状态已保存到 session_state.json")
