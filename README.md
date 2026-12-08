# ai-agent-learning
ai-agent-learning

                    AI Agent Developer
                           │
          ┌────────────────┼────────────────┐
          ↓                ↓                ↓
       LLM能力          Agent能力        工程能力
          │                │                │
     Prompt/Model      Tool Calling      API
     Structured       Agent Loop        FastAPI
     Output           Memory            Async
     Streaming        RAG               DB
     Context          Workflow          Docker
          │                │                │
          └────────────────┼────────────────┘
                           ↓
                    LangGraph
                           ↓
                  Production Agent
                  
# Day 01

## Learned

- Chat Model
- SystemMessage
- HumanMessage
- AIMessage
- invoke()
- stream()

## Project

CLI Streaming Chatbot

# Day 02

## Learned

- PromptTemplate
- ChatPromptTemplate
- System / Human Message
- prompt.invoke()
- prompt | model
- chain.invoke()
- 理解 Runnable / LCEL
- 完成 Python Tutor

# Day 03

## Learned

- Pydantic BaseModel
- Field
- with_structured_output()
- Structured Output
- ChatPromptTemplate + Structured Output
- prompt | structured_model
- 能拿 result.xxx
- 完成 Python Question Classifier

# Day 04

## Learned

- runnable_basic.py
- parallel.py
- tutor_chain.py
- interview_bot.py

# Day 05

## Learned

- stream_basic.py
- prompt_stream.py
- async_stream.py
- api.py

# Day 06

## Learned

- 知道 Trace 是什么
- 知道 Run 是什么
- 能配置 LangSmith
- 能看到一次 LLM 调用
- 能看到 Chain
- 能看到 Error
- 理解 Token Usage
- 理解 Latency
- 理解 Streaming vs Tracing
- 完成 Python Tutor

# Day 07

## Learned

- LLM Application Development

# Day 08

## Learned

Tool Calling 

- LLM → Tool Call
- Tool → Result
- Agent Loop

# Day 09

## Learned

- 独立设计一个 Agent Tool
- 使用 @tool
- 使用 Pydantic 定义参数
- 理解 Tool Schema
- 设计清晰的 Tool Description
- 处理 Tool 参数错误
- 处理 Tool 执行异常
- 编写多个 Tool
- 让 LLM 正确选择 Tool
- 理解什么样的函数不适合直接暴露给 Agent

# Day 10

## Learned

-Agent Loop / Tool Execution Orchestration

# Day 11

## Learned

- 使用 LangChain create_agent()
- 给 Agent 注册多个 Tool
- 理解 Agent 的输入输出
- 理解 Agent 如何自动调用 Tool
- 理解 Agent Loop 与 create_agent 的关系
- 使用 system prompt
- 使用 Agent State 的基础能力
- 使用 streaming
- 使用 LangSmith 观察 Agent
- 对比“手写 Agent”和“LangChain Agent”

# Day 12

## Learned

## 1. What is a Tool?

A Tool is a function that an Agent can call.

## 2. Tool Calling Flow

User
↓
LLM
↓
Tool Call
↓
Tool Execution
↓
Tool Result
↓
LLM
↓
Final Answer

## 3. Tool Structure

A Tool contains:

- name
- description
- input schema
- function
- output

## 4. Important Insight

The LLM does not directly execute Python code.

The LLM decides:

- which tool to call
- what arguments to provide

The application executes the tool.

## 5. Tool Design Principles

- Clear tool name
- Clear description
- Strong type hints
- Small responsibilities
- Predictable output

# Day 13

## Learned

## 1. Agent Loop

Agent repeatedly performs:

LLM
↓
Decision
↓
Tool Call
↓
Tool Result
↓
LLM
↓
Decision
↓
...

## 2. ReAct

ReAct can be understood as:

Reasoning
+
Acting

The important engineering concept is:

Decision
↓
Action
↓
Observation
↓
Decision

## 3. Workflow vs Agent

Workflow:

A → B → C → D

The developer defines the execution path.

Agent:

LLM → Tool A
    → Tool B
    → Tool C

The LLM dynamically decides the next action.

## 4. Message Flow

HumanMessage
↓
AIMessage
↓
ToolMessage
↓
AIMessage
↓
ToolMessage
↓
AIMessage

## 5. Key Insight

The core of an Agent is not simply having tools.

The core is:

LLM-driven dynamic decision making
+
Tool execution
+
Iteration

# Day 14

## Learned Agent State & Memory

## 1. Message History

Message History stores previous conversation messages.

## 2. State

State contains the data required by an Agent during execution.

Example:

State
├── messages
├── current_task
├── tool_results
└── other runtime data

## 3. Memory

Memory allows an Agent to retain and reuse information from previous interactions.

## 4. Thread

A thread represents an independent conversation/execution context.

## 5. Checkpointer

A checkpointer stores Agent state so it can be restored later.

## 6. thread_id

thread_id identifies a conversation/thread.

Different thread_ids should have independent state.

## 7. Important Difference

State:
Current runtime data.

Message History:
Conversation messages.

Memory:
Mechanism for retaining/reusing past information.

## 8. Key Insight

Agent
+
State
+
Persistence
=
Stateful Agent

# Day 15

## Learned Structured Output

## 1. Structured Output

Structured Output makes LLM responses conform to a predefined schema.

## 2. Pydantic

Pydantic provides:

- Data validation
- Type definitions
- Schema generation
- Structured Python objects

## 3. Schema

A schema defines:

- Field names
- Field types
- Field descriptions
- Allowed values

## 4. Structured Output vs Tool Calling

Structured Output:

LLM
↓
Structured Data

Tool Calling:

LLM
↓
Tool
↓
Tool Result

## 5. LLM Router

LLM
↓
Structured Output
↓
Intent
↓
Python Router
↓
Tool

## 6. Key Engineering Principle

Use LLM for language understanding.

Use deterministic code for business logic.

# Day 16

## Learned 实战

AI Agent
│
├── Model
│
├── Prompt
│
├── Tool
│
├── Tool Calling
│
├── Agent Loop
│
├── State
│
├── Conversation History
│
├── Memory
│
└── Structured Output
      │
      └── Pydantic

最终形成：

                 ┌──────────────┐
                 │     User     │
                 └──────┬───────┘
                        ↓
                 ┌──────────────┐
                 │    Agent     │
                 └──────┬───────┘
                        ↓
               ┌─────────────────┐
               │       LLM       │
               └────────┬────────┘
                        ↓
                 Need a Tool?
                   /       \
                 Yes        No
                  ↓          ↓
                Tool       Answer
                  ↓
             Tool Result
                  ↓
                 LLM
                  ↓
        Structured Output
                  ↓
          ResearchResult

# Day 17

## Learned RAG

基础
 创建 Document
 理解 page_content
 理解 metadata
Loader
 TextLoader
 Markdown Loader
 PyPDFLoader
 DirectoryLoader
实战
 加载 TXT
 加载 Markdown
 加载 PDF
 批量加载 Markdown
 打印 metadata
 统计 Document 数量
理解
 Loader 是干什么的？
 Loader 和 Splitter 有什么区别？
 为什么 PDF 通常会产生多个 Document？
 metadata 为什么对 RAG 很重要？

# Day 18

## Learned RAG Split

理论
 为什么需要 Chunking
 什么是 Chunk
 什么是 chunk_size
 什么是 chunk_overlap
 为什么需要 overlap
 Loader 和 Splitter 的区别
 split_text() 和 split_documents() 的区别
Coding
 RecursiveCharacterTextSplitter
 split_text()
 split_documents()
 TXT → Document → Chunk
 Markdown → Document → Chunk
 保留 metadata
 对比不同 chunk_size
 对比不同 overlap

# Day 19

## Learned RAG

Embedding Model
├── 语义质量
├── 向量维度
├── 语言支持
├── 延迟
├── 成本
├── 上下文长度
└── 部署方式

理论
 什么是 Embedding
 什么是 Vector
 什么是 Vector Dimension
 什么是 Similarity
 什么是 Cosine Similarity
 Query Embedding
 Document Embedding
Coding
 调用 Embedding API
 获取 Vector
 查看 Vector Dimension
 自己实现 Cosine Similarity
 比较两个文本的相似度
 使用 LangChain embed_query()
 使用 LangChain embed_documents()
 Document → Chunk → Vector
工程
 理解 Embedding Model 不能随便混用
 理解中文/日文/英文多语言支持
 理解 Embedding 的成本和延迟
 理解 Vector Search 不等于完整搜索系统

# Day 20

## Learned RAG

一定要把这个架构记住：

             Document
                 │
                 ▼
          Text Splitter
                 │
                 ▼
              Chunks
                 │
                 ▼
          Embedding Model
                 │
                 ▼
              Vectors
                 │
                 ▼
          ┌──────────────┐
          │ Vector Store │
          └──────────────┘
                 ▲
                 │
              Query
                 │
                 ▼
          Query Embedding
                 │
                 ▼
        Similarity Search
                 │
                 ▼
          Relevant Chunks

这是后面 RAG 的核心。

# Day 21

## Learned RAG

                 Knowledge Base
                       │
                 ┌─────┴─────┐
                 ↓           ↓
             Documents     Metadata
                 │
                 ↓
              Chunking
                 │
                 ↓
             Embedding
                 │
                 ↓
            Vector Store
                 │
                 ↓
             Retriever
                 │
        ┌────────┴────────┐
        ↓                 ↓
   Similarity            MMR
        │                 │
        └────────┬────────┘
                 ↓
          Relevant Docs
                 │
                 ↓
              RAG
                 │
                 ↓
                LLM

# Day 22

## Learned RAG

        AI Agent Knowledge RAG
                  │
                  ↓
             User Query
                  │
                  ↓
              Retriever
                  │
                  ↓
          Relevant Documents
                  │
                  ↓
                Context
                  │
                  ↓
               Prompt
                  │
                  ↓
                 LLM
                  │
                  ↓
                Answer
                  │
                  ↓
               Sources

# Day 23

## Learned RAG

                 RAG
                  │
          ┌───────┴────────┐
          ↓                ↓
       Indexing         Retrieval
          │                │
          ↓                ↓
      Documents          Query
          │                │
          ↓                ↓
      Chunking         Embedding
          │                │
          ↓                ↓
      Embedding       Vector Search
          │                │
          ↓          ┌─────┴──────┐
     Vector Store     ↓            ↓
                  Metadata       Top-K
                     │            │
                     └─────┬──────┘
                           ↓
                    Relevant Docs
                           │
                           ↓
                        Context
                           │
                           ↓
                         Prompt
                           │
                           ↓
                          LLM
                           │
                           ↓
                         Answer

# Day 24

## Learned RAG

                    Evaluation
                        │
          ┌─────────────┴─────────────┐
          ↓                           ↓
   Retrieval Eval              Answer Eval
          │                           │
          ↓                           ↓
     Recall@K                      Correctness
     MRR                            Relevance
     Hit@K

# Day 25

## Learned RAG

                    ┌── Rewrite ────────┐
                    │                   │
Question ───────────┼── Multi-Query ────┼── Retriever
                    │                   │
                    └── HyDE ───────────┘
                                            ↓
                                        Documents
                                            ↓
                                           LLM
                                            ↓
                                         Answer
                                            ↓
                                       Evaluation

# Day 26

## Learned RAG

# Day 27

## Learned RAG

# Day 28

## Learned Agent

                    Agent
                      │
             ┌────────┴────────┐
             │                 │
            LLM              Tools
             │                 │
             │            ┌────┼────┐
             │            │    │    │
             │          Search RAG  API
             │
             ▼
          Decision
             │
             ▼
        Tool Calling
             │
             ▼
        Tool Execution
             │
             ▼
         Observation
             │
             ▼
           State
             │
             ▼
            LLM
             │
             └──────────→ Loop

# Day 29

## Learned Agent

09:00
  ↓
Tool Schema
  ↓
Pydantic 参数校验
  ↓
bind_tools
  ↓
strict
  ↓
Tool Execution Error
  ↓
ToolMessage(status="error")
  ↓
Structured Output
  ↓
Tool Routing
  ↓
完整 Agent
  ↓
测试

# Day 30

## Learned Agent

State = Agent 当前运行过程中需要携带的信息。

                     User
                          │
                          ↓
                 ┌────────────────┐
                 │     Agent      │
                 └───────┬────────┘
                         │
          ┌──────────────┴──────────────┐
          ↓                             ↓
   Short-term Memory              Long-term Memory
          │                             │
     Checkpointer                     Store
          │                             │
     thread_id                       user_id
          │                             │
          └──────────────┬──────────────┘
                         ↓
                 Context Engineering
                         ↓
                        LLM
RAG VS Memory
|      | RAG       | Memory      |
| ---- | --------- | ----------- |
| 数据来源 | 外部知识库     | Agent/用户历史  |
| 典型对象 | Documents | User facts  |
| 查询   | Query     | User/Thread |
| 目的   | 知识增强      | 个性化/连续性     |
| 更新   | 知识库更新     | Agent 交互产生  |
| 例子   | 公司技术文档    | 用户喜欢 Python |

# Day 31

## Learned Langgraph Agent Loop

                              USER
                               │
                               ↓
                        ┌─────────────┐
                        │   THREAD    │
                        └──────┬──────┘
                               ↓
                        ┌─────────────┐
                        │    STATE    │
                        └──────┬──────┘
                               ↓
                        ┌─────────────┐
                        │    AGENT    │
                        │     LLM     │
                        └──────┬──────┘
                               ↓
                       Conditional Edge
                         /           \
                        /             \
                  Tool Call          Final
                     ↓                ↓
               ┌──────────┐          END
               │ ToolNode │
               └────┬─────┘
                    ↓
                Tool Result
                    ↓
                  State
                    ↓
                  Agent
                    ↑
                    │
                    └──── Loop


Memory:
State
 ↓
Checkpointer
 ↓
thread_id

Long-term:
User
 ↓
Store
 ↓
Memory Retrieval
 ↓
Context
 ↓
Agent


# Day 32

## Learned Langgraph Agent State

Agent State
    │
    ├── Messages
    │
    ├── Task State
    │
    ├── Tool Results
    │
    ├── Retrieved Documents
    │
    ├── Intermediate Results
    │
    └── Metadata

# Day 33

## Learned Langgraph Agent Interrupt

                    ┌──────────────┐
                    │     User     │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │    Agent     │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │  Tool Call   │
                    └──────┬───────┘
                           ↓
                    High Risk?
                     /           \
                   No             Yes
                   ↓               ↓
                Tool          interrupt()
                                   ↓
                              Checkpoint
                                   ↓
                               Human
                              /      \
                        Approve      Reject
                           ↓            ↓
                         Tool          END
                           ↓
                         Agent
                           ↓
                          END

# Day 34

## Learned Langgraph Agent Persistence Persistence 解决 Agent 状态能不能保存

                         User
                          │
                          ↓
                    ┌───────────┐
                    │ thread_id │
                    └─────┬─────┘
                          ↓
                    ┌───────────┐
                    │ Checkpoint│
                    └─────┬─────┘
                          ↓
                       State
                          ↓
                     ┌────────┐
                     │ Agent  │
                     └───┬────┘
                         ↓
                     Tool Call
                         ↓
                   High Risk?
                    /       \
                  No         Yes
                  ↓           ↓
                Tool      interrupt
                              ↓
                         Checkpoint
                              ↓
                            Human
                              ↓
                       Command(resume)
                              ↓
                           Agent
                              ↓
                         Checkpoint
                              ↓
                            END

RAG → Tool Calling → Agent → State → Memory → LangGraph → HITL → Persistence

# Day 35

## Learned Langgraph Agent Stream Streaming 解决 Agent 执行过程能不能实时看到

                       LangGraph
                           │
                           ▼
                      graph.stream
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
     updates            messages            custom
        │                  │                  │
        │                  │                  │
        ▼                  ▼                  ▼
    Node状态             Token             自定义事件
        │                  │                  │
        └──────────────────┼──────────────────┘
                           ▼
                      Backend Stream
                           │
                           ▼
                      SSE / WebSocket
                           │
                           ▼
                        React UI


# Day 36

## Learned LangGraph Streaming + FastAPI + SSE

- 理解 LangGraph 的 astream() 和 stream_mode
- 理解 messages 与 custom 两种流式模式
- 成功启动 FastAPI 服务
- 通过 POST /chat/stream 获取 SSE 响应
- 使用 httpx 客户端实时打印模型输出
- 能够解释 StreamingResponse 和 SSE 的区别

# Day 37

## Learned LangGraph Streaming + FastAPI + SSE + Persistence

- 能够解释 MessagesState 的作用
- 能够解释 Checkpointer 与 thread_id 的关系
- 同一 thread_id 的第二轮能够引用上一轮信息
- 不同 thread_id 的会话相互隔离
- FastAPI 接口可以持续返回 SSE token
- 能够说明 MemorySaver 重启后为什么会丢失数据
- 能够区分短期记忆与长期记忆

# Day 38

## Learned LangGraph Streaming + FastAPI + SSE + Persistence(sqlite)

- 理解 Checkpoint、Thread 和 Store 的区别
- 安装并使用 AsyncSqliteSaver
- 将 FastAPI Agent 接入 SQLite
- 同一 thread_id 可以恢复历史消息
- 重启服务后仍能恢复之前的会话
- 使用 aget_state_history 查看 checkpoint
- 理解 SQLite 与 PostgreSQL 的适用场景

# Day 39

## Learned LangGraph Streaming + FastAPI + SSE + Persistence + Store

- 理解 Checkpointer 与 Store 的区别
- 独立完成 Store 的 put/get/search/delete 操作
- 能够解释 namespace、key 和 value
- 将 Store 接入 LangGraph 节点
- 通过 user_id 读取对应的长期记忆
- 验证同一用户的不同 thread_id 能共享资料
- 验证不同用户的资料相互隔离
- 理解 InMemoryStore 不能提供重启后的持久化

# Day 40

## Learned LangGraph 语义检索、Embedding 与自动提取

用户输入
   ↓
LLM 提取记忆
   ↓
Embedding
   ↓
Store 保存
   ↓
语义检索
   ↓
注入 Agent Context

# Day 41

## Learned LangGraph Agent Memory Engineering：记忆去重、更新、遗忘机制与质量评估

- 实现 Memory Importance 判断
- 实现结构化 Memory Schema
- 实现 Embedding 相似度检测
- 实现 Memory Merge
- 实现 Memory Update
- 理解 TTL 和 Confidence
- 完成 MemoryManager

# Day 42

## MCP 核心概念与架构

- 能够解释 Host、Client、Server 的区别
- 能够区分 Tools、Resources、Prompts
- 理解 JSON-RPC 与传输层的区别
- 能够说明 stdio 与 Streamable HTTP 的使用场景
- 完成本地能力注册表代码
- 完成至少 3 个测试
- 画出 LangGraph + MCP Client + MCP Server 架构图

# Day 43

## MCP Server

- 安装并记录 MCP Python SDK 版本
- 使用 MCPServer 创建真实 MCP Server
- 成功注册并调用 search_notes Tool
- 成功读取 research://topics Resource
- 成功获取 create_research_prompt Prompt
- 通过 MCP Inspector 验证三类能力
- pytest 正常与错误场景测试通过
- 能解释 Server、Client 与 Host 的职责边界

# Day 44

## MCP Client：发现工具与调用工具

- 成功使用 stdio 连接 Day 43 的 Server
- 读取服务端身份、协议版本与能力信息
- 动态发现 Tools，并打印参数 Schema
- 成功调用 search_notes 并检查 is_error
- 读取 research://topics Resource
- 获取 create_research_prompt Prompt
- 封装可复用的 ResearchMCPClient
- 能够解释 MCP Client 的连接生命周期

# Day 45

## MCP 与 LangGraph Agent 集成

- 成功通过 Streamable HTTP 连接 MCP Server
- 通过 MCPAdapter 动态发现工具
- 成功创建 LangChain Agent
- Agent 能根据用户问题选择 MCP 工具
- 工具结果能够返回模型并生成最终答案
- 测试正常结果与空搜索结果
- 理解工具发现、模型决策、执行和结果反馈的完整循环
- 为潜在危险的工具设计权限或审批机制

# Day 46

## AI Agent 工程化：模块化与分层架构

- 模块拆分: 确认 API、Service、Agent、配置分别位于独立模块。
- 依赖注入: 让测试通过 FakeResearchService 运行，不依赖真实 API Key。
- 错误处理: 为 Agent 执行失败增加日志，并避免向客户端暴露内部异常。
- 扩展工具: 把 Day 45 的 MCP 工具接入 Agent 层，而不是塞进 API 路由。
- 回归测试: 执行 pytest -q，确认修改没有破坏现有接口。

# Day 47

## 配置管理、环境隔离与密钥安全

- 配置集中在 Settings 中，不再散落在业务代码里
- API Key 使用 SecretStr，并且没有真实默认值
- 错误环境名称和非法超时参数会触发校验错误
- .env 已被 Git 忽略，.env.example 不含真实密钥
- 测试可以不读取本地 .env 文件
- 测试请求不依赖真实模型 API
- 理解 get_settings 的缓存行为

# Day 48

## 日志、异常处理与可观测性

- 项目使用统一的 logging 配置
- 每个 HTTP 请求都能关联 request_id
- 响应头返回 X-Request-ID
- 日志记录请求状态码和耗时
- Agent 执行成功或失败时有对应日志
- 异常响应不包含内部堆栈和敏感信息
- 日志不输出 API Key、完整 Authorization 头或敏感用户内容
- pytest 全部通过

# Day 49

## Agent 超时、重试、限流与熔断

超时 Timeout
限制一次操作最多等待多久。防止请求无限等待，但不保证远端操作一定停止。

重试 Retry
对暂时性错误再次尝试，例如短暂网络中断或服务端返回 503。

限流与并发限制
控制单位时间内允许多少请求，以及同时允许多少任务执行，防止服务过载。

熔断 Circuit Breaker
当依赖服务持续失败时，暂时拒绝新的调用，避免把资源继续浪费在故障服务上。

- Agent 整体执行具有超时限制
- 理解指数退避与随机抖动
- 只对明确的暂时性异常进行重试
- 设置单进程并发限制
- 实现并测试速率限制
- 修正熔断器的失败阈值与半开逻辑
- 理解超时后远端操作仍可能继续
- pytest 全部通过

![Agent 韧性架构图](docs/images/resilience-architecture.png)

# Day 50

## Agent 评测与自动化回归测试

Agent 评测至少要覆盖四个维度：
1. 答案质量
答案是否正确、完整、相关，有没有编造事实？
2. 工具行为
是否调用了正确的工具？参数是否合理？有没有不必要的重复调用？
3. 可靠性
空结果、工具报错、超时或无效输入时，系统能否按预期处理？
4. 性能与成本
任务耗时多少？调用了多少次模型和工具？Token 成本是否超出预算？

- 建立固定的 Agent 评测数据集
- 实现规则评测器并理解关键词匹配的局限
- 运行真实 Agent 评测并保存 JSON 结果
- 使用 pytest 测试评测逻辑
- 能检查 Agent 是否调用了指定工具
- 理解单元测试、集成测试和模型评测的区别
- 能比较修改前后的通过率、耗时和工具调用表现
- 理解 LLM-as-a-Judge 的风险与适用范围

# Day 51

## Agent 版本管理与实验对比

- 完成两个版本的配置文件
确保版本号、Prompt、模型参数、数据集版本均可追踪。
- 运行两个实验并生成 JSON
确认每次运行都有独立 run_id 和配置指纹。
- 完成实验对比与 pytest
验证不同数据集或评测器的结果不会被误比较。
- 加入 Git commit 信息
让每个实验结果都能追溯到代码版本。
- 接入真实 Agent
替换模拟指标，记录实际通过率和延迟；成本未知时明确标记。

# Day 52

## CI/CD 与 Agent 自动化质量门禁 - AI Agent 项目的自动化质量流水线

### GitHub Actions 的四个概念：
- Workflow：完整的自动化流程。
- Event：触发条件，例如 push 或 pull_request。
- Job：一组在同一运行环境中执行的任务。
- Step：Job 中的具体步骤，例如安装依赖、执行测试

- 创建 GitHub Actions 工作流
push、pull_request 和手动触发均可运行。
- 本地检查与 CI 检查一致
Ruff 和 pytest 在本地都能运行。
- 质量门禁测试通过
覆盖通过、低通过率、高延迟和非法指标。
- 验证失败会阻断流水线
故意制造测试失败，确认 CI 状态为失败。
- 理解真实模型评测的接入方式
知道示例指标与真实评测结果的区别，并能说明成本和密钥风险。
- 配置必需的合并检查
如果使用 Pull Request 工作流，设置分支保护或 Rulesets。

# Day 53

## Docker 容器化与 Agent 环境一致性

- 本地 FastAPI 服务可正常启动
确认 /health 返回成功。
- Dockerfile 构建成功
docker compose build 无错误。
- 容器启动与端口映射正常
可以从宿主机访问 localhost:8000。
- 日志和健康检查正常
能查看容器日志，健康检查最终通过。
- 密钥没有进入镜像或 Git
检查 .dockerignore、.gitignore 和配置注入方式。
- CI 可以构建 Docker 镜像
将 docker build 加入 GitHub Actions。

# Day 54

## Agent 部署、环境隔离与发布策略

- 区分开发、测试、生产环境
知道各环境应使用独立配置、密钥和数据源。
- 构建带 Git SHA 的 Docker 镜像
能够根据提交记录找到对应镜像版本。
- 通过环境变量指定 Compose 镜像
不修改 YAML 即可切换运行版本。
- 验证候选版本
检查健康接口、日志和核心 Agent 接口。
- 完成回滚演练
能够切回已知可用的旧镜像。
- 理解 Agent 发布风险
能够说明质量退化、成本变化与工具副作用如何处理。

# Day 55

## 项目整合与工程化验收

- 架构与接口：Route、Service、Agent 的职责清晰，初始化接口一致
- 配置与安全：密钥通过环境配置注入，不进入仓库、镜像和日志
- 可观测性：请求 ID、关键日志、异常和耗时可追踪
- 韧性策略：超时、有限重试、并发控制、限流和故障处理已验证
- 测试分层：单元测试与集成测试可独立执行，不默认调用真实模型
- Agent 评测：数据集、评估规则、结果报告和质量门禁可复现
- CI：代码检查、自动测试和镜像构建通过
- 容器部署：镜像可构建，容器能启动，健康检查可访问
- 发布与回滚：镜像有明确版本，知道如何切换回已验证版本

# Day 56

## 生产部署架构与运行环境

- 完成项目目录与 Python 虚拟环境搭建
- 使用 Pydantic Settings 加载环境配置
- 实现 FastAPI 首页、健康检查和 Agent 服务入口
- 为关键接口编写 pytest 自动化测试
- 验证 testing 配置和生产环境调试保护
- 创建 .gitignore，确保本地 .env 不进入 Git
- 画出一张 AI Agent 生产部署架构图

![AI Agent 生产部署架构图](docs/images/production-architecture.png)

# Day 57

## Docker 基础与容器化 Agent 服务

- 已理解 Dockerfile、Image、Container 的区别
- 已创建 Dockerfile
- 已创建 .dockerignore，并排除 .env
- 已成功构建 ai-agent-api:day57 镜像
- 已成功启动容器并完成端口映射
- 已通过 /health 或 /docs 验证服务
- 已查看容器日志，并能停止和删除容器

# Day 58

## 健康检查与服务启动管理

- 理解容器运行状态、存活检查和就绪检查的区别
- 在 FastAPI 中实现 /health/live
- 在 FastAPI 中实现 /health/ready
- 三个健康检查测试全部通过
- 在 Dockerfile 中配置 HEALTHCHECK
- 能够查看 Docker 健康状态并解释 unhealthy 的含义
- 理解 FastAPI lifespan 的启动与关闭职责

# Day 59

## AI Agent 可观测性：日志、指标与链路追踪

- 能解释 Logs、Metrics、Traces 的区别
- 实现带 request_id 的请求日志中间件
- 日志中包含状态码与请求耗时
- 使用 Counter 记录请求次数
- 使用 Histogram 记录请求耗时
- 访问 /metrics 并查看指标文本
- 运行 pytest，确认原有测试与新增测试通过
- 能说明如何记录模型 Token 用量，以及日志脱敏原则

# Day 60

## AI Agent 可靠性设计：超时、重试、降级与熔断
![Agent 韧性架构图](docs/images/resilience-architecture.png)

- 理解 Timeout、Retry、Fallback、Circuit Breaker 的区别
- 使用 HTTPX 配置连接、读取、写入和连接池超时
- 使用 Tenacity 实现最多 3 次重试
- 能够区分可重试和不可重试错误
- 实现主模型失败后的备用模型降级
- 实现 CLOSED、OPEN、HALF_OPEN 三种熔断状态
- 运行熔断器测试并验证恢复过程
- 能够解释 Agent 总执行时间预算与幂等性

# Day 61

## Token Budget 与成本控制

生产环境的成本控制策略
1.控制上下文长度
2.模型分级路由
任务  模型策略
意图分类    低成本模型
简单信息提取  低成本模型
普通问答    默认模型
复杂推理    高能力模型
复杂代码生成  高能力模型
3.设置 Agent 执行上限
4.预算超限时如何处理？
Agent 准备调用模型
        ↓
检查 Token Budget
        ↓
   是否超预算？
     /       \
   否         是
   ↓          ↓
调用模型    停止执行
   ↓          ↓
记录实际用量  返回预算超限提示
   ↓
继续 Agent

还可以根据业务需求选择：
- 降低模型等级。
- 压缩历史上下文。
- 减少 RAG 检索数量。
- 减少后续工具调用。
- 提前结束任务并返回已有结果。

完成项：
- 创建 app/budget.py，实现 TokenUsage 和 TokenBudget
- 创建 tests/test_budget.py，5 个测试全部通过
- 实现模型调用前的预算检查
- 实现模型调用后的实际 Token 统计
- 计算 Input / Output Token 成本
- 将预算管理器接入一个 LangGraph 模型节点
- 设置 LangGraph recursion_limit
- 实现预算超限时的友好错误处理


# Day 62

## Context Engineering 与 Memory Management

- 理解 System Prompt、History、Memory、RAG 的区别
- 使用 InMemorySaver 实现短期记忆
- 理解 thread_id 的作用和会话隔离
- 使用 graph.get_state() 查看会话状态
- 实现历史消息裁剪
- 使用 InMemoryStore 保存长期记忆
- 实现长期记忆读取和检索
- 理解 Checkpointer 与 Store 的区别

# Day 63

## 上下文压缩与信息优先级（Context Compression & Information Prioritization）

- 理解 Context Window、Truncation、Summarization 的区别
- 理解为什么不能只保留最近 N 条消息
- 掌握 system、goal、constraint、fact 等信息优先级
- 创建 day63_context_compression 项目
- 实现 ContextItem 和优先级映射
- 实现信息去重与优先级排序
- 实现 Token Budget 检查
- 实现必须保留信息的超预算异常处理
- 运行 main.py，观察压缩结果
- 运行 pytest，5 项测试全部通过
- 能够解释 Day 62 与 Day 63 的区别

# Day 64

## 长期记忆存储、检索与更新（Long-term Memory Storage, Retrieval & Update）

- 理解短期记忆与长期记忆的区别
- 理解 LangGraph Checkpointer 和 Store
- 设计 Memory 数据结构
- 完成 SQLite 数据库初始化
- 实现 Memory CRUD
- 实现重复记忆检测
- 实现记忆冲突保护与更新
- 实现关键词 Memory Retrieval
- 将 MemoryStore 接入 LangGraph
- 验证程序重启后数据仍然存在
- 完成 8 个 pytest 测试

# Day 65

## Agent 并发控制与速率限制

- 理解并发数与请求频率的区别
- 理解 RPM、TPM、HTTP 429、Retry-After
- 使用 asyncio.Semaphore 限制并发数
- 使用 asyncio.Lock 实现请求频率控制
- 实现指数退避和随机抖动
- 完成 RequestController 请求控制器
- 运行 pytest，测试全部通过
- 理解单进程限流与分布式限流的区别

# Day 66

## 幂等性、重复执行与任务去重

- 理解幂等性与重复执行问题
- 理解 Idempotency Key 的用途
- 理解 request_hash 与幂等键的区别
- 使用 SQLite UNIQUE 约束防止重复任务
- 实现 create_or_get 原子任务创建逻辑
- 实现重复请求结果缓存
- 实现相同 Key、不同请求的冲突检测
- 完成 3 个 pytest 测试并通过
- 理解外部副作用与 Exactly Once 的限制

# Day 67

## 故障恢复、Checkpoint 与补偿机制

- 理解 Checkpoint、Resume、Recovery 的区别
- 理解 Saga 和 Compensation 的作用
- 创建 checkpoint.py，实现状态保存与读取
- 创建 services.py，实现正向操作和补偿操作
- 创建 workflow.py，实现逐步保存 Checkpoint
- 实现失败后逆序补偿
- 实现补偿步骤去重
- pytest 三个基础测试全部通过
- 完成任务 A：模拟中途崩溃并恢复
- 完成任务 B：模拟补偿失败并重试

# Day 68

## 安全边界、输入校验与 Prompt Injection

- 理解 Direct Prompt Injection 和 Indirect Prompt Injection
- 理解可信指令与不可信数据的区别
- 使用 Pydantic 实现请求字段校验
- 限制用户 ID 和输入长度
- 实现 SecurityPolicy
- 使用 JSON 序列化构造安全 Prompt
- 实现 Mock LLM 和 Knowledge Agent
- 测试直接注入拦截
- 测试间接注入文档可以作为数据分析
- 理解工具参数必须由服务端校验
- 阅读 OWASP Prompt Injection 文档

# Day 69

## 权限控制与工具白名单（Tool Permissions & Allowlist）

- 创建 day69_tool_permissions 项目目录
- 实现 UserContext、ToolCall 和 ToolResult
- 实现 viewer、researcher、operator、admin 四种角色
- 实现 ToolRegistry 和工具参数白名单
- 实现 ToolRouter 服务端权限检查
- 实现高风险操作审批流程
- 完成 7 个 pytest 测试并全部通过
- 验证无权限用户无法执行 delete_file
- 验证模型额外传入的参数会被拒绝
- 能够解释为什么不能只用 System Prompt 控制工具权限

# Day 70

## 可靠性综合演练与故障注入（Reliability Testing & Fault Injection）

- 理解 Fault Injection 的作用和应用场景
- 能够使用 asyncio.wait_for 实现超时控制
- 能够区分可重试和不可重试异常
- 实现 Timeout + Retry + Fallback
- 完成故障模拟器 faults.py
- 完成 Checkpoint 保存与读取
- 完成 ReliabilityAgent
- 完成 4 个 pytest 测试文件
- 成功运行 python main.py
- 成功运行 pytest -v
- 理解故障恢复与幂等性的关系
- 整理故障演练报告

# Day 71

## Planning：复杂任务规划与动态执行

- 理解 Planning 的核心概念
- 理解 Task Decomposition
- 理解 ReAct 架构
- 理解 Plan-and-Execute 架构
- 理解 Dynamic Planning
- 能够设计 PlanningState
- 实现 Planner Node
- 实现 Executor Node
- 实现 Evaluator Node
- 实现 Replanner Node
- 使用 LangGraph 连接四个 Node
- 成功运行完整工作流
- 成功模拟任务失败
- 成功触发动态重新规划
- 完成 pytest 自动化测试


# Day 72

## 任务分解、依赖关系与执行顺序

- 理解 Task Dependency 和 DAG 的概念
- 能够画出任务依赖关系图
- 理解 Kahn 拓扑排序算法
- 实现 topological_sort()
- 能够检测不存在的依赖任务
- 能够检测循环依赖
- 实现任务顺序执行
- 上游任务失败时，下游任务变成 blocked
- 完成 LangGraph 调度流程封装
- pytest 测试全部通过

# Day 73

## 多 Agent 角色设计与职责边界

- 定义 Researcher、Analyst、Reviewer 三个角色
- 为每个角色定义 responsibility
- 使用 Pydantic 定义输入输出契约
- 为每个角色设置 allowed_tools
- 实现工具调用权限检查
- 实现三个独立 Agent 函数
- 使用 LangGraph 组织多 Agent 工作流
- 实现 Reviewer 反馈和最大评审轮数控制
- 测试未授权工具调用
- 测试完整协作流程

# Day 74

## Agent Handoff 与结果交接
一个 Agent 完成当前职责后，将任务控制权和必要的数据正式交给另一个 Agent。

- 理解 Agent Handoff 与 State Sharing 的区别
- 理解 Data Transfer 和 Control Transfer
- 使用 Pydantic 定义 HandoffEnvelope
- 定义 handoff_id、task_id、发送方和接收方
- 实现 create_handoff()
- 实现 accept_handoff() 和 reject_handoff()
- 校验非法交接对象
- 实现 Researcher → Analyst 交接
- 实现 Analyst → Reviewer 交接
- 使用 LangGraph 组织完整交接流程
- 完成交接协议和工作流测试

# Day 75

## 并行研究与结果合并（Parallel Research & Result Merging）

- 理解串行执行与并行执行的区别
- 理解 LangGraph Send 的用途
- 理解 Annotated + operator.add Reducer
- 成功创建 day75_parallel_research 项目
- 成功动态分发三个研究主题
- 成功收集多个 Worker 的结果
- 成功实现结果去重与来源合并
- 成功识别并保留冲突结果
- pytest 全部通过


# Day 76

## 工具沙箱与高风险操作审批

- 理解 Tool Risk Level
- 定义 LOW / MEDIUM / HIGH
- 实现 ToolDefinition
- 实现 PolicyEngine
- 实现 ApprovalManager
- 实现 SafeToolExecutor
- 实现 Sandbox Path Check
- 完成至少 5 个测试用例

# Day 77

## 长流程暂停、恢复与人工介入

- 理解 Checkpoint
- 理解 Interrupt
- 理解 Resume
- 创建 AgentState
- 实现 CheckpointStore
- 实现可暂停的 Workflow
- 模拟程序退出后恢复
- 完成人工审批后 Resume

# Day 78

## Agent Evaluation：评测集与评分标准

- 理解 Agent Evaluation 的作用
- 创建包含 8 个用例的 Evaluation Dataset
- 实现 Agent Target Function
- 实现 Correctness Evaluator
- 实现 Tool Usage、Safety、Completion Evaluator
- 实现 Evaluation Runner 和加权评分
- 使用 pytest 测试 Evaluator
- 输出 Evaluation Report，并理解 V1/V2 对照评测

# Day 79

## 回归测试、对照实验与错误分析

- 理解 Regression Testing 的作用
- 理解 A/B Testing 和 Regression Testing 的区别
- 实现 V1 / V2 两个 Agent 版本
- 实现统一 Evaluation Runner
- 实现 Regression Detector
- 实现 A/B Comparison
- 实现 Failure Analysis
- 实现 Release Gate 自动上线门禁
- 使用 pytest 验证回归问题

# Day 80

## 高级架构阶段项目验收

- 完成系统整体架构图
- 完成 Orchestrator 统一调度入口
- 完成 Planner 任务规划
- 完成至少两个 Agent 的协作流程
- 完成 Tool Safety 风险控制
- 危险操作必须经过人工审批
- 完成 Checkpoint 状态保存
- 完成 Resume 恢复流程
- 完成 Evaluation Dataset 和评测报告
- 完成 V1/V2 Regression 对比
- 完成 Release Gate 发布判断
- 完成 architecture.md 和 known_issues.md


# Day 81

## Research & Knowledge Agent 需求与架构设计

- 明确 Research & Knowledge Agent 的使用场景和项目目标
- 完成六个核心模块的职责划分
- 理解 Client → FastAPI → Service → LangGraph 的架构
- 创建 docs/requirements.md
- 创建 docs/architecture.md
- 创建 app/schemas/research.py
- 创建 app/agents/state.py
- 创建测试文件并通过 4 项测试
- 明确 Day 82–90 的项目开发方向

# Day 82

## 文档导入、解析与元数据管理（Document Ingestion）

- 安装 pypdf、langchain-core、langchain-text-splitters
- 实现 PDF 文件加载
- 实现 TXT 文件加载
- 实现 Markdown 文件加载
- 统一使用 LangChain Document 数据结构
- 实现 Metadata 自动生成
- 实现 RecursiveCharacterTextSplitter
- 增加中文文本切分规则
- 实现 DocumentService.ingest()
- 处理文件不存在、格式不支持和解析失败
- 完成 7 项单元测试
- 成功导入一份真实 PDF 并检查页码
- 成功运行 TXT / Markdown 导入测试

# Day 83

## 知识库索引、检索与过滤（Knowledge Base Indexing & Retrieval）

- 安装 langchain-openai、langchain-chroma、chromadb
- 实现 EmbeddingService
- 理解 embed_query 和 embed_documents 的区别
- 实现 Chroma VectorStore
- 实现 Document 向量写入
- 实现 Chunk ID 生成
- 实现 similarity_search Top-K 检索
- 实现 similarity_search_with_score
- 实现 Metadata Filtering
- 实现 KnowledgeRetriever
- 实现 KnowledgeBaseService
- 完成 7 项单元测试
- 使用真实 Embedding API 完成语义检索
- 验证不同用户之间的 Metadata 隔离
- 验证向量数据库持久化，重启后仍能查询

# Day 84

## 研究任务规划与工具调用（Research Planning & Tool Calling）

- 安装 langchain-tavily 等依赖并配置 API Key
- 使用 Pydantic 定义 ResearchStep
- 使用 Pydantic 定义 ResearchPlan
- 扩展 ResearchState，增加研究计划和执行结果
- 实现 knowledge_search 工具
- 实现 web_search 工具
- 理解 bind_tools 和 tool_choice
- 实现 ResearchGraph 和 ToolNode
- 实现 Planner → Executor → Tool 的执行循环
- 实现 ResearchService 统一入口
- 完成 6 项单元测试
- 真实运行一次研究任务，检查计划和工具调用结果

# Day 85

## 证据汇总、引用溯源与研究报告生成

- 创建 schemas.py，定义 Evidence、Source、ResearchReport 等数据模型
- 实现 EvidenceExtractor，能够解析 Web Search 结果
- 实现知识库结果解析，并保留 document_id、filename、page
- 实现 EvidenceDeduplicator，能够去除重复证据
- 实现 SourceTracker，生成 S1、S2 等引用编号
- 实现 EvidenceAggregator，串联证据提取、去重和来源追踪
- 实现 ReportGenerator，使用 with_structured_output 生成结构化报告
- 实现 CitationManager，校验 Evidence ID 并渲染 Markdown 引用
- 修改 ResearchService，串联 Day 84 和 Day 85
- 编写单元测试，并通过 pytest
- 实际运行 Research Agent，生成一份带来源的研究报告

交付物	验收标准
Evidence 模型	统一表示 Web 和知识库证据
EvidenceAggregator	能整理多步骤搜索结果
SourceTracker	能生成唯一来源编号
ReportGenerator	能生成结构化研究报告
CitationManager	能校验引用并输出 Markdown
ResearchService	能返回完整研究报告
单元测试	核心证据和引用逻辑测试通过

今天真正需要掌握的核心能力：不是让 Agent 搜到更多资料，而是让 Agent 的每个重要结论都能够追溯到真实证据。

# Day 86

## 任务状态、流式进度与执行记录

- 创建 app/tasks 模块和任务数据模型
- 实现 TaskStatus 和 TaskEventType
- 使用 SQLite 创建 tasks 表
- 使用 SQLite 创建 task_events 表
- 实现 TaskRepository 的创建、查询、更新功能
- 实现 TaskManager 的任务生命周期管理
- 将现有 ResearchService 接入任务管理模块
- 在真实研究流程中报告进度事件
- 实现 POST /api/tasks
- 实现 GET /api/tasks
- 实现 GET /api/tasks/{task_id}
- 实现 SSE 事件接口
- 实现 Last-Event-ID 断线恢复读取
- 完成 SQLite Repository 单元测试
- 完成端到端任务执行测试
- 验证成功和失败两种任务状态
- 验证服务重启后历史任务仍然存在

# Day 87

## 端到端测试、质量评估与回归
### Research Agent 评估指标
评估维度	评估内容	评价方式
Retrieval Recall	是否找到了相关资料	自动计算
Retrieval Precision	检索结果中相关资料占比	自动计算
Evidence Coverage	重要结论是否有证据支持	规则 + 人工
Answer Relevance	回答是否切题	LLM Judge
Answer Correctness	回答是否符合参考事实	规则 + LLM Judge
Citation Accuracy	引用是否真实存在	自动计算
Citation Relevance	引用是否支持对应结论	规则 + 人工
Task Success Rate	任务是否成功完成	自动计算
Latency	完成任务耗时	自动计算

- 建立 unit、integration、e2e 三层测试目录
- 配置 pytest.ini 和测试标记
- 建立 conftest.py 共享 Fixture
- 完成 DocumentParser 单元测试
- 完成 Retriever 单元测试
- 完成 CitationManager 单元测试
- 实现 Retrieval Recall@K 评估器
- 实现 Retrieval Precision@K 评估器
- 实现 Citation Validity 评估器
- 实现 Answer Keyword Coverage 评估器
- 建立 research_dataset.jsonl，至少包含 20 个用例
- 完成 ResearchService 集成测试
- 完成 TaskManager 成功和失败测试
- 完成 Research Agent 端到端测试
- 实现 Evaluation Runner 并生成 JSON 报告
- 保存 Agent v1.0 基准评测结果
- 实现 Agent 版本回归比较程序
- 验证质量下降时评估程序能够返回非零退出码

# Day 88

## 性能、成本、安全与可靠性测试

- 已创建 PerformanceMetrics，支持耗时统计和 P50/P95/P99
- 已创建 CostTracker，支持多个模型调用的 Token 累加
- 已实现模型调用成本估算
- 已实现研究问题输入校验
- 已编写安全输入测试
- 已测试 Prompt Injection 不会直接获得工具执行权限
- 已测试异步请求超时
- 已测试外部服务异常
- 已验证任务失败时状态为 failed
- 已运行 50 次并发 API 查询测试
- 已运行 pytest 完整测试集
- 已整理性能、成本、安全与可靠性测试报告

# Day 89

## Docker 部署、README 与架构图

- 已完善 Dockerfile，能够成功构建镜像
- 已创建 .dockerignore，排除 .env 和无关文件
- 已创建 .env.example，完成配置模板
- 已创建 compose.yaml
- 已配置容器端口、环境变量和数据 Volume
- 已成功运行 docker compose up -d --build
- 容器 Health Check 状态为 healthy
- 已通过 Swagger 验证 API
- 已验证 SSE 流式响应
- 已验证 SQLite / Chroma 数据持久化
- 已编写完整 README.md
- 已绘制系统架构图
- 已绘制 Agent 执行流程图
- 已整理 Docker 部署命令和项目测试说明
- 已验证干净环境下可以按照 README 启动项目