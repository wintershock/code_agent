export type StageTag = 'idle' | 'help' | 'review' | 'followup';

export interface ConversationItem {
  id: string;
  role: 'user' | 'agent';
  content: string;
  stage: StageTag;
  timestamp: number;
}

export interface ProblemPayload {
  id: string;
  title: string;
  description: string;
  constraints: string[];
  samples: Array<{ input: string; output: string }>;
}

export interface ProblemResponse {
  problem: ProblemPayload;
  initialConversation: ConversationItem[];
}

export interface HelpRequestPayload {
  sessionId: string;
  problemId: string;
  codeDraft: string;
  question: string;
}

export interface HelpResponse {
  stage: StageTag;
  messageType: 'hint';
  content: string;
  tips: string[];
  traceId: string;
}

export interface SubmitResponse {
  stage: StageTag;
  messageType: 'analysis';
  verdict: 'pass' | 'fail';
  issues: string[];
  suggestions: string[];
}

export interface FollowUpResponse {
  stage: StageTag;
  messageType: 'question';
  questions: string[];
}

const mockProblem: ProblemPayload = {
  id: 'two-sum',
  title: '两数之和',
  description:
    '给定一个整数数组 nums 和一个目标值 target，请你在该数组中找出和为目标值的那两个整数，并返回他们的数组下标。',
  constraints: [
    '每种输入只会对应一个答案',
    '不能重复使用数组中的同一个元素',
    'nums 长度 2-10^4，数值范围 [-10^9, 10^9]'
  ],
  samples: [
    {
      input: 'nums = [2,7,11,15], target = 9',
      output: '[0,1]'
    },
    {
      input: 'nums = [3,2,4], target = 6',
      output: '[1,2]'
    }
  ]
};

const initialConversation: ConversationItem[] = [
  {
    id: 'msg-1',
    role: 'agent',
    content: '欢迎来到算法教练 Demo，请先通读题目，如需提示可点击“求助提示”。',
    stage: 'idle',
    timestamp: Date.now()
  }
];

const mockHints = [
  '思考是否可以一边遍历一边记录已经见过的数字索引。',
  '尝试把“需要的另一个数字”作为键，看看下一步如何快速命中。'
];

const mockIssues = [
  '缺少对 target 不存在时的返回值处理。',
  '没有覆盖输入长度小于 2 的边界。'
];

const followUpQuestions = [
  '如果输入数据在流式到达，如何改造当前方案？',
  '当数组规模达到 10^6 时，你的实现会遇到什么瓶颈？'
];

function simulateResponse<T>(payload: T, delay = 600): Promise<T> {
  return new Promise((resolve) => setTimeout(() => resolve(payload), delay));
}

export function fetchProblem(): Promise<ProblemResponse> {
  return simulateResponse({ problem: mockProblem, initialConversation });
}

export function requestHelp(payload: HelpRequestPayload): Promise<HelpResponse> {
  const tips = [...mockHints];
  if (!payload.codeDraft.trim()) {
    tips.push('建议先写出变量含义和暴力解法，再逐步优化。');
  }
  return simulateResponse({
    stage: 'help',
    messageType: 'hint',
    content: '尝试用哈希表记录“需要的另一个数”，再遍历数组寻找匹配。',
    tips,
    traceId: `trace-${Date.now()}`
  });
}

export function submitSolution(): Promise<SubmitResponse> {
  const pass = Math.random() > 0.5;
  return simulateResponse({
    stage: 'review',
    messageType: 'analysis',
    verdict: pass ? 'pass' : 'fail',
    issues: pass ? [] : mockIssues,
    suggestions: pass
      ? ['可以在日志中记录命中次数，便于后续性能分析。']
      : ['补充输入校验；针对 edge cases 写 2-3 个单元测试。']
  }, 800);
}

export function fetchFollowUp(): Promise<FollowUpResponse> {
  return simulateResponse({
    stage: 'followup',
    messageType: 'question',
    questions: followUpQuestions
  }, 500);
}
