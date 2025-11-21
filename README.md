# 算法面试教练Agent系统

## 项目介绍
这是一个基于AI的算法面试教练系统，旨在帮助用户准备算法面试。系统通过模拟面试官角色，提供题目讲解、思路引导、代码审查和追问等功能，覆盖完整的算法面试流程。

## 系统架构
系统采用模块化设计，以状态机为核心驱动面试流程，主要包含以下组件：

1. **主脑编排器(Coach Orchestrator)** - 系统核心，负责协调各模块工作
2. **面试流程状态机** - 管理七个标准教学阶段的状态转换
3. **四大核心子模块**:
   - 题型识别与套路归纳模块
   - 引导式思路教练模块
   - 代码与边界检查模块
   - 面试官追问模块

## 目录结构
```
/algorithm_coach/
│
├── orchestrator/           # 主脑编排器
│   ├── __init__.py
│   ├── coach.py            # 主控制逻辑
│   └── logger.py           # 日志系统
│
├── state_machine/          # 面试状态机
│   ├── __init__.py
│   ├── states.py           # 状态定义
│   ├── transitions.py      # 状态转换规则
│   └── validators.py       # 状态验证器
│
├── modules/                # 核心功能模块
│   ├── __init__.py
│   ├── problem_recognizer/ # 题型识别模块
│   ├── thought_coach/      # 思路教练模块
│   ├── code_reviewer/      # 代码检查模块
│   └── interviewer/        # 面试官追问模块
│
├── models/                 # 数据模型与结构
│   ├── __init__.py
│   ├── problem.py          # 问题模型
│   ├── user.py             # 用户模型
│   └── session.py          # 会话模型
│
├── utils/                  # 工具函数
│   ├── __init__.py
│   └── helpers.py          # 通用辅助函数
│
├── config/                 # 配置文件
│   ├── __init__.py
│   └── settings.py         # 系统配置
│
├── interface/              # 用户界面
│   ├── __init__.py
│   └── cli.py              # 命令行接口
│
├── tests/                  # 测试文件
│   ├── __init__.py
│   └── test_state_machine.py  # 状态机测试
│
├── requirements.txt        # 项目依赖
└── main.py                 # 程序入口点
```

## 快速开始
1. 安装依赖
```bash
pip install -r requirements.txt
```

2. 运行系统
```bash
python main.py
```
#晨晨咪请看👇👇👇
## 前端 Demo 运行指南
面向尚未安装 Node.js/npm 的合作者，按照以下步骤即可在本地预览前端界面：

### 1. 环境准备
1. **安装 Node.js（自带 npm）**
   - 访问 <https://nodejs.org/> 下载 LTS 版本（建议 18.x 或 20.x）。
   - 安装向导中勾选 “Add to PATH”，完成后重新打开 PowerShell/终端。
2. **（仅 Windows）解除脚本限制**
   - PowerShell 以普通或管理员身份执行：
     ```powershell
     Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
     ```
   - 输入 `Y` 确认，关闭并重新打开 PowerShell。
3. **验证 npm 可用**
   ```powershell
   npm -v
   node -v
   ```

### 2. 拉起前端开发服务器
1. 进入前端目录：
   ```powershell
   Set-Location "d:\CSFC\7103 Data Mining\code_coach\CascadeProjects\windsurf-project\frontend"
   ```
2. 安装依赖：
   ```powershell
   npm install
   ```
3. 启动本地服务器：
   ```powershell
   npm run dev
   ```
   控制台会输出访问地址（默认 <http://localhost:5173/>）。
4. 打开浏览器，访问日志中提示的地址即可看到 Demo 页面。

> 如果后续需要停止服务，回到运行 `npm run dev` 的终端，按 **Ctrl + C** 即可。

## 项目进度
当前正在进行第一天的架构设计，已完成：

1. ✅ 项目基础结构搭建
   - 创建了清晰的目录结构
   - 设置了基本的依赖管理文件
   - 初始化了各个模块的框架

2. ✅ 状态机基本框架设计
   - 实现了状态基类和状态上下文
   - 设计了状态转换规则和验证机制
   - 创建了初始的状态行为定义
   - 实现了状态持久化与恢复功能

## 开发者指南

### 开发者A职责
- 项目基础结构搭建
- 状态机框架设计与实现
- 算法题型分类体系构建
- 提示生成策略实现
- 用户界面开发

### 开发者B职责
- 模块交互协议设计
- 异常处理策略规划
- 代码逻辑检查算法实现
- 追问系统开发
- 测试用例准备

### 协作流程
- 每天工作结束前进行30分钟同步
- 使用共享的测试数据和接口定义
- 模块间通过预定义接口通信，减少依赖

## 联系方式
如有任何问题，请联系项目负责人。
