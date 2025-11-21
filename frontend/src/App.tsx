import { useEffect, useMemo, useState } from 'react';
import type {
  ConversationItem,
  FollowUpResponse,
  HelpRequestPayload,
  ProblemPayload,
  ProblemResponse,
  StageTag,
  SubmitResponse,
} from './services/mockService';
import {
  fetchProblem,
  fetchFollowUp,
  requestHelp,
  submitSolution,
} from './services/mockService';

const SESSION_ID = 'demo-session-001';

type UIStage = 'idle' | 'help' | 'review' | 'followup';

function App() {
  const [problem, setProblem] = useState<ProblemPayload | null>(null);
  const [conversation, setConversation] = useState<ConversationItem[]>([]);
  const [codeDraft, setCodeDraft] = useState('');
  const [question, setQuestion] = useState('目前思路卡在如何快速查找另一个数字。');
  const [uiStage, setUiStage] = useState<UIStage>('idle');
  const [isHelpLoading, setIsHelpLoading] = useState(false);
  const [isSubmitLoading, setIsSubmitLoading] = useState(false);
  const [isFollowUpLoading, setIsFollowUpLoading] = useState(false);
  const [reviewResult, setReviewResult] = useState<SubmitResponse | null>(null);
  const [followUp, setFollowUp] = useState<FollowUpResponse | null>(null);

  useEffect(() => {
    async function bootstrap() {
      try {
        const payload: ProblemResponse = await fetchProblem();
        setProblem(payload.problem);
        setConversation(payload.initialConversation);
      } catch (error) {
        console.error('加载题目失败', error);
      }
    }
    bootstrap();
  }, []);

  const stageLabel = useMemo(() => {
    switch (uiStage) {
      case 'help':
        return '求助提示';
      case 'review':
        return '代码批改';
      case 'followup':
        return '面试追问';
      default:
        return '准备中';
    }
  }, [uiStage]);

  const appendConversation = (item: Omit<ConversationItem, 'id' | 'timestamp'>) => {
    setConversation((prev) => [
      ...prev,
      {
        id: `msg-${prev.length + 1}`,
        timestamp: Date.now(),
        ...item,
      },
    ]);
  };

  const safeProblemId = problem?.id ?? 'unknown-problem';

  const handleRequestHelp = async () => {
    if (!problem || isHelpLoading) return;
    setIsHelpLoading(true);
    const payload: HelpRequestPayload = {
      sessionId: SESSION_ID,
      problemId: safeProblemId,
      codeDraft,
      question,
    };

    appendConversation({
      role: 'user',
      stage: 'help',
      content: `【求助】${question}`,
    });

    try {
      const response = await requestHelp(payload);
      setUiStage('help');
      appendConversation({
        role: 'agent',
        stage: response.stage,
        content: `${response.content}\n提示：${response.tips.join(' / ')}`,
      });
    } catch (error) {
      console.error('请求提示失败', error);
    } finally {
      setIsHelpLoading(false);
    }
  };

  const handleSubmit = async () => {
    if (!problem || isSubmitLoading) return;
    setIsSubmitLoading(true);
    appendConversation({
      role: 'user',
      stage: 'review',
      content: '【提交】请帮我批改当前解答。',
    });

    try {
      const result = await submitSolution();
      setUiStage('review');
      setReviewResult(result);
      appendConversation({
        role: 'agent',
        stage: result.stage,
        content:
          result.verdict === 'pass'
            ? '通过：实现满足样例需求，可进入追问环节。'
            : `未通过。发现的问题：${result.issues.join('；')}。`,
      });
    } catch (error) {
      console.error('批改失败', error);
    } finally {
      setIsSubmitLoading(false);
    }
  };

  const handleFollowUp = async () => {
    if (!problem || isFollowUpLoading) return;
    setIsFollowUpLoading(true);
    appendConversation({
      role: 'agent',
      stage: 'followup',
      content: '准备面试追问...',
    });
    try {
      const response = await fetchFollowUp();
      setUiStage('followup');
      setFollowUp(response);
      appendConversation({
        role: 'agent',
        stage: response.stage,
        content: response.questions.map((q, idx) => `${idx + 1}. ${q}`).join('\n'),
      });
    } catch (error) {
      console.error('获取追问失败', error);
    } finally {
      setIsFollowUpLoading(false);
    }
  };

  const canRequestHelp = !isHelpLoading && !!problem;
  const canSubmit = !isSubmitLoading && !!problem;
  const canFollowUp = !isFollowUpLoading && !!problem && reviewResult !== null;

  return (
    <div className="app-shell">
      <header className="app-header">
        <div>
          <h1>算法面试教练 · Demo</h1>
          <p>快速演示：解题 → 求助 → 批改 → 追问的端到端流程</p>
        </div>
        <div className={`stage-pill stage-${uiStage}`}>
          当前阶段：<strong>{stageLabel}</strong>
        </div>
      </header>

      <main className="content-grid">
        <section className="panel problem-panel">
          <h2>题目 · {problem?.title ?? '加载中...'}</h2>
          <p className="problem-desc">{problem?.description}</p>
          <div className="problem-meta">
            <h3>约束条件</h3>
            <ul>
              {problem?.constraints.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
            <h3>样例</h3>
            <ul>
              {problem?.samples.map((sample) => (
                <li key={sample.input}>
                  <span>输入：{sample.input}</span>
                  <span>输出：{sample.output}</span>
                </li>
              ))}
            </ul>
          </div>
        </section>

        <section className="panel code-panel">
          <div className="panel-header">
            <h2>代码编辑区</h2>
            <span>（暂用 textarea，可后续替换为 Monaco）</span>
          </div>
          <textarea
            className="code-editor"
            value={codeDraft}
            onChange={(e) => setCodeDraft(e.target.value)}
            placeholder="在此粘贴或编写你的解题代码..."
          />
          <label className="question-label">
            困惑描述
            <textarea
              className="question-input"
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="写下你卡住的点，便于 Agent 提供针对性提示"
            />
          </label>
          <div className="action-bar">
            <button onClick={handleRequestHelp} disabled={!canRequestHelp}>
              {isHelpLoading ? '求助中...' : '求助提示'}
            </button>
            <button onClick={handleSubmit} disabled={!canSubmit}>
              {isSubmitLoading ? '批改中...' : '提交评测'}
            </button>
            <button onClick={handleFollowUp} disabled={!canFollowUp}>
              {isFollowUpLoading ? '生成中...' : '查看追问'}
            </button>
          </div>
        </section>

        <section className="panel conversation-panel">
          <div className="panel-header">
            <h2>对话与提示</h2>
            <span>展示 Mock 流程中的 Agent 与用户发言</span>
          </div>
          <div className="conversation-list">
            {conversation.map((item) => (
              <article key={item.id} className={`message ${item.role}`}>
                <header>
                  <span>{item.role === 'agent' ? 'Agent' : '用户'}</span>
                  <small>{new Date(item.timestamp).toLocaleTimeString()}</small>
                </header>
                <pre>{item.content}</pre>
                <footer>
                  <span className={`tag tag-${item.stage}`}>{item.stage}</span>
                </footer>
              </article>
            ))}
          </div>
        </section>

        <section className="panel summary-panel">
          <div className="panel-header">
            <h2>批改结果 & 追问</h2>
          </div>
          <div className="summary-section">
            <h3>批改概览</h3>
            {reviewResult ? (
              <div className={`verdict verdict-${reviewResult.verdict}`}>
                <strong>{reviewResult.verdict === 'pass' ? '通过' : '未通过'}</strong>
                <ul>
                  {(reviewResult.issues.length ? reviewResult.issues : reviewResult.suggestions).map(
                    (text) => (
                      <li key={text}>{text}</li>
                    ),
                  )}
                </ul>
              </div>
            ) : (
              <p>尚未提交，暂无批改信息。</p>
            )}
          </div>
          <div className="summary-section">
            <h3>面试追问</h3>
            {followUp ? (
              <ol>
                {followUp.questions.map((q) => (
                  <li key={q}>{q}</li>
                ))}
              </ol>
            ) : (
              <p>完成批改后可生成追问问题。</p>
            )}
          </div>
        </section>
      </main>
    </div>
  );
}

export default App;
