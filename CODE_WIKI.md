# TradingAgents-CN 代码百科全书

> **项目版本**: v1.0.1  
> **最后更新**: 2026-05-08  
> **描述**: 基于多智能体与大模型的中文股票分析学习平台

---

## 📖 目录

1. [项目概述](#1-项目概述)
2. [系统架构](#2-系统架构)
3. [核心模块详解](#3-核心模块详解)
4. [智能体系统](#4-智能体系统)
5. [数据层架构](#5-数据层架构)
6. [API接口参考](#6-api接口参考)
7. [配置管理](#7-配置管理)
8. [依赖关系](#8-依赖关系)
9. [运行指南](#9-运行指南)

---

## 1. 项目概述

### 1.1 项目简介

**TradingAgents-CN** 是一个基于多智能体（Multi-Agent）和大语言模型（LLM）的股票分析系统，面向中文用户提供 A股、港股和美股的综合分析能力。

```python
# 项目定位
定位: 学习和研究用途，不构成投资建议
支持市场: A股、港股、美股
技术栈: LangGraph + FastAPI + Vue 3
许可证: Apache 2.0 (开源部分) + 专有许可证 (商业部分)
```

### 1.2 核心特性

| 特性 | 描述 |
|------|------|
| 多智能体协作 | 市场分析师、基本面分析师、新闻分析师、社交媒体分析师协同工作 |
| 辩论机制 | 看涨/看跌研究员进行投资辩论 |
| 风险管理 | 三种风险偏好（激进/保守/中性）的风险评估 |
| 多数据源 | MongoDB缓存、Tushare、AKShare、BaoStock 等 |
| 多LLM支持 | OpenAI、Google、DeepSeek、阿里百炼、智谱AI 等 |
| 实时进度 | SSE/WebSocket 实时推送分析进度 |
| 报告导出 | 支持 Markdown/Word/PDF 格式导出 |

### 1.3 项目结构

```
/workspace/
├── tradingagents/           # 核心多智能体框架
│   ├── agents/              # 智能体定义
│   ├── graph/              # LangGraph 工作流
│   ├── llm_clients/        # LLM 客户端工厂
│   ├── llm_adapters/       # LLM 适配器
│   ├── dataflows/          # 数据流处理
│   ├── config/             # 配置管理
│   ├── constants/          # 常量定义
│   ├── models/             # 数据模型
│   └── utils/              # 工具函数
├── app/                    # FastAPI 后端
│   ├── routers/           # API 路由
│   ├── services/          # 业务服务
│   ├── models/            # Pydantic 模型
│   ├── core/              # 核心配置
│   ├── worker/            # 后台任务
│   └── middleware/        # 中间件
├── frontend/              # Vue 3 前端
├── web/                   # Web 应用入口
├── cli/                   # 命令行工具
├── examples/              # 示例代码
├── tests/                 # 测试用例
├── scripts/               # 运维脚本
├── docs/                  # 项目文档
└── docker/                # Docker 配置
```

---

## 2. 系统架构

### 2.1 整体架构图

```
┌─────────────────────────────────────────────────────────────────────┐
│                         TradingAgents-CN 架构                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐            │
│  │   Vue 3     │────▶│   FastAPI   │────▶│   LangGraph │            │
│  │  Frontend   │     │   Backend   │     │   Multi-Agent│            │
│  └─────────────┘     └──────┬──────┘     └──────┬──────┘            │
│        │                    │                   │                    │
│        │              ┌─────▼─────┐     ┌──────▼──────┐            │
│        │              │  MongoDB  │     │  Toolkit    │            │
│        │              │   Redis   │     │  (Tools)    │            │
│        │              └───────────┘     └─────────────┘            │
│        │                                       │                    │
│  ┌─────▼───────────────────────────────────────────────▼─────┐      │
│  │                        Data Sources                         │      │
│  │  ┌─────────┐  ┌─────────┐  ┌─────────┐  ┌─────────┐   │      │
│  │  │ Tushare │  │ AKShare │  │BaoStock │  │  Finnhub│   │      │
│  │  └─────────┘  └─────────┘  └─────────┘  └─────────┘   │      │
│  └──────────────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────────────┘
```

### 2.2 核心技术栈

| 层级 | 技术 | 说明 |
|------|------|------|
| **前端** | Vue 3 + Vite + Element Plus | SPA 单页应用 |
| **后端** | FastAPI + Uvicorn | RESTful API |
| **智能体框架** | LangGraph | 多智能体编排 |
| **LLM 集成** | LangChain | 模型调用抽象 |
| **数据库** | MongoDB + Redis | 持久化 + 缓存 |
| **任务调度** | APScheduler | 定时同步任务 |
| **容器化** | Docker + Docker Compose | 跨平台部署 |

### 2.3 数据流架构

```
用户请求 ──▶ FastAPI ──▶ 认证/鉴权 ──▶ 业务服务
                                     │
                    ┌────────────────┼────────────────┐
                    ▼                ▼                ▼
              ┌──────────┐    ┌──────────┐    ┌──────────┐
              │ MongoDB  │    │  Redis   │    │ LLM API  │
              │  (数据)   │    │ (缓存)   │    │ (推理)   │
              └──────────┘    └──────────┘    └──────────┘
                                                  │
                                                  ▼
                                          ┌──────────────┐
                                          │ LangGraph    │
                                          │ Multi-Agent  │
                                          └──────────────┘
                                                  │
                    ┌────────────────┬───────────┴───────────┐
                    ▼                ▼                       ▼
              ┌──────────┐    ┌──────────┐           ┌──────────┐
              │ 分析师   │    │ 研究员   │           │ 风险管理 │
              │ 团队     │    │ 团队     │           │ 团队     │
              └──────────┘    └──────────┘           └──────────┘
```

---

## 3. 核心模块详解

### 3.1 tradingagents 核心模块

#### 3.1.1 graph/ - LangGraph 工作流

| 文件 | 职责 | 关键类/函数 |
|------|------|-------------|
| `trading_graph.py` | 主入口，编排所有智能体 | `TradingAgentsGraph` |
| `setup.py` | 构建 StateGraph | `GraphSetup` |
| `conditional_logic.py` | 条件分支逻辑 | `ConditionalLogic` |
| `propagation.py` | 状态初始化和传播 | `Propagator` |
| `reflection.py` | 历史记忆反思 | `Reflector` |
| `signal_processing.py` | 信号处理 | `SignalProcessor` |

**TradingAgentsGraph 类** (trading_graph.py:191-1173)

```python
class TradingAgentsGraph:
    """多智能体股票分析系统的主协调器"""
    
    def __init__(
        self,
        selected_analysts: List[str] = ["market", "social", "news", "fundamentals"],
        debug: bool = False,
        config: Dict[str, Any] = None
    ):
        """初始化图结构"""
        
    def propagate(
        self,
        company_name: str,
        trade_date: str,
        progress_callback=None,
        task_id=None
    ) -> Tuple[Any, Dict]:
        """执行分析流程"""
        
    def process_signal(self, full_signal: str, stock_symbol=None) -> Dict:
        """处理信号，提取核心决策"""
```

**GraphSetup 类** (setup.py:33-267)

```python
class GraphSetup:
    """构建 LangGraph StateGraph"""
    
    def setup_graph(
        self,
        selected_analysts: List[str] = ["market", "social", "news", "fundamentals"]
    ) -> CompiledGraph:
        """构建并编译工作流图"""
        # 1. 创建分析师节点 (Market, Social, News, Fundamentals)
        # 2. 创建研究员节点 (Bull, Bear Researcher)
        # 3. 创建研究经理节点
        # 4. 创建交易员节点
        # 5. 创建风险分析节点
        # 6. 定义边和条件分支
        # 7. 编译返回
```

#### 3.1.2 llm_clients/ - LLM 客户端工厂

**工厂模式架构**

```
llm_clients/
├── __init__.py          # 导出 create_llm_client 工厂函数
├── factory.py            # LLM 客户端工厂
├── base_client.py        # 基础客户端抽象
├── openai_client.py      # OpenAI 兼容客户端
├── google_client.py      # Google AI 客户端
├── anthropic_client.py   # Anthropic 客户端
├── provider_keys.py      # Provider 键映射
├── model_catalog.py      # 模型目录
└── validators.py         # 配置验证器
```

**create_llm_client 工厂函数** (factory.py:27-50)

```python
def create_llm_client(
    provider: str,
    model: str,
    base_url: Optional[str] = None,
    **kwargs
) -> BaseLLMClient:
    """
    根据 provider 创建对应的 LLM 客户端
    
    支持的 provider:
    - openai: OpenAI GPT 系列
    - google: Google Gemini 系列
    - anthropic: Anthropic Claude 系列
    - deepseek: DeepSeek 系列
    - qwen: 阿里通义千问
    - glm: 智谱 AI
    - siliconflow: SiliconFlow 聚合
    - openrouter: OpenRouter 聚合
    - aihubmix: AIHubMix 聚合
    """
```

#### 3.1.3 agents/ - 智能体定义

**智能体工厂函数** (agents/__init__.py)

```python
# 分析师
create_market_analyst()           # 市场分析师
create_fundamentals_analyst()     # 基本面分析师
create_news_analyst()             # 新闻分析师
create_social_media_analyst()      # 社交媒体分析师

# 研究员
create_bull_researcher()          # 看涨研究员
create_bear_researcher()         # 看跌研究员
create_research_manager()         # 研究经理

# 交易员
create_trader()                   # 交易员

# 风险管理
create_risky_debator()           # 激进派
create_safe_debator()            # 保守派
create_neutral_debator()         # 中立派
create_risk_manager()             # 风险经理
```

#### 3.1.4 dataflows/ - 数据流处理

**关键模块**

| 文件 | 职责 |
|------|------|
| `interface.py` | 统一数据接口 |
| `stock_data_service.py` | 股票数据服务 |
| `stock_api.py` | 股票 API |
| `data_source_manager.py` | 数据源管理 |
| `realtime_news_utils.py` | 实时新闻工具 |

#### 3.1.5 config/ - 配置管理

| 文件 | 职责 |
|------|------|
| `config_manager.py` | 配置管理器 (已废弃) |
| `database_manager.py` | 数据库管理器 |
| `mongodb_storage.py` | MongoDB 存储 |
| `runtime_settings.py` | 运行时设置 |
| `usage_models.py` | 使用量模型 |

#### 3.1.6 constants/ - 常量定义

**数据源枚举** (constants/data_sources.py)

```python
class DataSourceCode(str, Enum):
    # 缓存
    MONGODB = "mongodb"
    
    # A股数据源
    TUSHARE = "tushare"
    AKSHARE = "akshare"
    BAOSTOCK = "baostock"
    
    # 美股数据源
    YFINANCE = "yfinance"
    FINNHUB = "finnhub"
    YAHOO_FINANCE = "yahoo_finance"
    ALPHA_VANTAGE = "alpha_vantage"
```

### 3.2 app 后端模块

#### 3.2.1 核心入口 (app/main.py)

```python
# 应用生命周期
@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动阶段
    setup_logging()
    await init_db()
    bridge_config_to_env()  # 配置桥接
    # 启动调度器
    scheduler.start()
    
    yield
    
    # 关闭阶段
    scheduler.shutdown()
    await close_db()
```

#### 3.2.2 服务层 (app/services/)

| 服务 | 职责 |
|------|------|
| `config_service.py` | 系统配置管理 |
| `config_provider.py` | 配置提供者 |
| `analysis_service.py` | 股票分析服务 |
| `stock_data_service.py` | 股票数据服务 |
| `quotes_service.py` | 行情数据服务 |
| `news_data_service.py` | 新闻数据服务 |
| `screening_service.py` | 股票筛选服务 |
| `queue_service.py` | 任务队列服务 |
| `notifications_service.py` | 通知服务 |
| `websocket_manager.py` | WebSocket 管理 |

#### 3.2.3 API 路由 (app/routers/)

| 路由模块 | 端点前缀 | 职责 |
|----------|----------|------|
| `analysis.py` | `/api/analysis` | 股票分析 API |
| `stocks.py` | `/api/stocks` | 股票信息 API |
| `screening.py` | `/api/screening` | 股票筛选 API |
| `queue.py` | `/api/queue` | 任务队列 API |
| `favorites.py` | `/api/favorites` | 自选股 API |
| `config.py` | `/api/config` | 配置管理 API |
| `reports.py` | `/api/reports` | 报告导出 API |
| `notifications.py` | `/api/notifications` | 通知 API |
| `sse.py` | `/api/stream` | SSE 流式 API |
| `sync.py` | `/api/sync` | 数据同步 API |
| `scheduler.py` | - | 调度器管理 |

#### 3.2.4 后台任务 (app/worker/)

| 任务 | 职责 |
|------|------|
| `akshare_sync_service.py` | AKShare 数据同步 |
| `tushare_sync_service.py` | Tushare 数据同步 |
| `baostock_sync_service.py` | BaoStock 数据同步 |
| `news_data_sync_service.py` | 新闻数据同步 |
| `quotes_ingestion_service.py` | 实时行情入库 |

---

## 4. 智能体系统

### 4.1 智能体架构图

```
                    ┌─────────────────────────────────────────┐
                    │         TradingAgents Multi-Agent       │
                    └─────────────────────────────────────────┘
                                        │
        ┌───────────────────────────────┼───────────────────────────────┐
        │                               │                               │
        ▼                               ▼                               ▼
┌───────────────┐              ┌───────────────┐              ┌───────────────┐
│  Analyst Team │              │Research Team │              │ Risk Team     │
├───────────────┤              ├───────────────┤              ├───────────────┤
│ Market Analyst│              │ Bull Researcher│             │ Risky Debator │
│ Fundamentals  │─────────────▶│ Bear Researcher│────────────▶│ Safe Debator  │
│ News Analyst  │              │ Research Manager│             │ Neutral Debator│
│ Social Analyst│              │                │             │ Risk Judge    │
└───────────────┘              └───────────────┘              └───────────────┘
        │                               │                               │
        └───────────────────────────────┼───────────────────────────────┘
                                        │
                                        ▼
                               ┌───────────────┐
                               │    Trader     │
                               │   Agent       │
                               └───────────────┘
```

### 4.2 分析师团队 (Analyst Team)

#### 4.2.1 Market Analyst (市场分析师)

**职责**: 分析股票的技术面数据

```python
# 使用的工具
- get_stock_market_data_unified    # 统一市场数据
- get_YFin_data_online             # Yahoo Finance 在线
- get_stockstats_indicators_report # 技术指标报告
```

**输出**: 技术分析报告，包括：
- 价格趋势
- 成交量分析
- 技术指标（MA, MACD, RSI 等）
- 支撑位/阻力位

#### 4.2.2 Fundamentals Analyst (基本面分析师)

**职责**: 分析股票的财务数据

```python
# 使用的工具
- get_stock_fundamentals_unified   # 统一基本面数据
- get_china_stock_data            # 中国股票数据
- get_finnhub_company_insider_*   # 内部人交易
- get_simfin_*                    # 财务报表
```

**输出**: 基本面分析报告，包括：
- 财务报表摘要
- 盈利能力指标
- 估值指标（PE, PB）
- 财务健康状况

#### 4.2.3 News Analyst (新闻分析师)

**职责**: 分析新闻和市场情绪

```python
# 使用的工具
- get_stock_news_unified          # 统一新闻工具
- get_global_news_openai          # 全球新闻
- get_google_news                 # Google 新闻
- get_finnhub_news                # Finnhub 新闻
```

**输出**: 新闻分析报告，包括：
- 关键新闻摘要
- 市场情绪评估
- 正面/负面事件

#### 4.2.4 Social Analyst (社交媒体分析师)

**职责**: 分析社交媒体讨论

```python
# 使用的工具
- get_stock_sentiment_unified     # 统一情绪分析
- get_stock_news_openai          # 新闻情绪
- get_reddit_stock_info          # Reddit 讨论
```

**输出**: 社交媒体报告，包括：
- 讨论热度
- 社区情绪
- 舆论趋势

### 4.3 研究团队 (Research Team)

#### 4.3.1 Bull Researcher (看涨研究员)

**职责**: 从正面角度研究股票，形成看涨论点

```python
class BullResearcher:
    def analyze(self, state: AgentState) -> AgentState:
        # 1. 汇总分析师报告中的正面信息
        # 2. 生成看涨投资论点
        # 3. 更新辩论状态
```

#### 4.3.2 Bear Researcher (看跌研究员)

**职责**: 从负面角度研究股票，形成看跌论点

```python
class BearResearcher:
    def analyze(self, state: AgentState) -> AgentState:
        # 1. 汇总分析师报告中的负面信息
        # 2. 生成看跌投资论点
        # 3. 更新辩论状态
```

#### 4.3.3 Research Manager (研究经理)

**职责**: 监督辩论并做出投资决策

```python
class ResearchManager:
    def decide(self, state: AgentState) -> AgentState:
        # 1. 评估看涨/看跌论点
        # 2. 决定投资立场
        # 3. 生成投资计划
        # 4. 调用 Trader 执行
```

### 4.4 交易员 (Trader)

**职责**: 基于研究决策制定交易策略

```python
class Trader:
    def trade(self, state: AgentState) -> AgentState:
        # 1. 评估当前市场状况
        # 2. 制定入场/出场策略
        # 3. 设置止损/止盈
        # 4. 生成最终交易计划
```

**输出**: 交易决策，包括：
- 操作方向（买入/卖出/持有）
- 建议价格
- 止损位
- 止盈位
- 风险收益比

### 4.5 风险管理团队 (Risk Management Team)

#### 4.5.1 三种风险偏好

| 角色 | 风险偏好 | 职责 |
|------|----------|------|
| Risky Debator | 高风险 | 激进投资策略 |
| Safe Debator | 低风险 | 保守投资策略 |
| Neutral Debator | 中风险 | 平衡投资策略 |

#### 4.5.2 Risk Judge (风险经理)

**职责**: 综合评估风险，做出最终风险决策

```python
class RiskManager:
    def assess(self, state: AgentState) -> AgentState:
        # 1. 收集三种风险偏好意见
        # 2. 评估整体风险水平
        # 3. 给出风险等级（高/中/低）
        # 4. 生成最终风险建议
```

### 4.6 辩论机制

```
Bull Researcher ←────── 辩论 ──────▶ Bear Researcher
       │                                       │
       └─────────▶ Research Manager ◀─────────┘
                           │
                           ▼
                      ┌────────┐
                      │ Trader │
                      └────────┘
                           │
       ┌───────────────────┼───────────────────┐
       ▼                   ▼                   ▼
Risky Analyst ──▶ Safe Analyst ──▶ Neutral Analyst
       │                   │                   │
       └───────────────────┼───────────────────┘
                           ▼
                    ┌────────────┐
                    │ Risk Judge │
                    └────────────┘
```

**辩论轮次控制** (conditional_logic.py)

```python
class ConditionalLogic:
    def __init__(
        self,
        max_debate_rounds: int = 1,        # 投资辩论轮次
        max_risk_discuss_rounds: int = 1    # 风险讨论轮次
    ):
        self.max_debate_rounds = max_debate_rounds
        self.max_risk_discuss_rounds = max_risk_discuss_rounds
    
    def should_continue_debate(self, state: AgentState) -> str:
        """判断是否继续辩论"""
        # 基于轮次和状态决定
        return "Bear Researcher" | "Research Manager"
    
    def should_continue_risk_analysis(self, state: AgentState) -> str:
        """判断是否继续风险分析"""
        return "Safe Analyst" | "Neutral Analyst" | "Risk Judge"
```

---

## 5. 数据层架构

### 5.1 数据源注册表

```python
# tradingagents/constants/data_sources.py

DATA_SOURCE_REGISTRY = {
    "mongodb": {
        "name": "MongoDB 缓存",
        "priority": 1,  # 最高优先级
        "features": ["本地缓存", "最快速度", "离线可用"]
    },
    "tushare": {
        "name": "Tushare",
        "priority": 2,
        "features": ["历史行情", "实时行情", "财务数据", "基本面数据"]
    },
    "akshare": {
        "name": "AKShare",
        "priority": 3,
        "features": ["开源免费", "A股+港股", "实时行情"]
    },
    "baostock": {
        "name": "BaoStock",
        "priority": 4,
        "features": ["免费A股", "历史数据"]
    }
}
```

### 5.2 降级机制

```
请求数据
    │
    ▼
┌─────────────────┐
│  1. MongoDB     │ ← 优先使用缓存
│     缓存        │
└────────┬────────┘
         │ 命中?
    ┌────┴────┐
    │ Yes     │ No
    ▼         ▼
  返回    ┌─────────────────┐
  缓存    │  2. Tushare     │
          │     (A股优先)    │
          └────────┬────────┘
                   │ 成功?
              ┌────┴────┐
              │ Yes     │ No
              ▼         ▼
            返回     ┌─────────────────┐
            数据    │  3. AKShare     │
                    │  (免费备用)      │
                    └────────┬────────┘
                             │ 成功?
                        ┌────┴────┐
                        │ Yes     │ No
                        ▼         ▼
                      返回     ┌─────────────────┐
                      数据    │  4. BaoStock     │
                              │  (最终备用)      │
                              └────────┬────────┘
                                       │ 成功?
                                  ┌────┴────┐
                                  │ Yes     │ No
                                  ▼         ▼
                                返回     返回错误
                                数据
```

### 5.3 数据集合

**MongoDB 数据集合**

| 集合名 | 描述 |
|--------|------|
| `stock_basic_info` | 股票基本信息 |
| `stock_daily_quotes` | 日K线数据 |
| `stock_minute_quotes` | 分钟级行情 |
| `stock_financial_data` | 财务数据 |
| `stock_news` | 新闻数据 |
| `market_quotes` | 实时行情快照 |
| `token_usage` | Token 使用记录 |
| `analysis_reports` | 分析报告 |
| `system_config` | 系统配置 |

### 5.4 数据同步策略

```python
# 同步任务调度
scheduler.add_job(
    run_tushare_basic_info_sync,
    CronTrigger(hour=6, minute=30),  # 每天 6:30
    id="tushare_basic_info_sync"
)

scheduler.add_job(
    run_akshare_quotes_sync,
    IntervalTrigger(minutes=5),  # 每 5 分钟
    id="akshare_quotes_sync"
)
```

---

## 6. API 接口参考

### 6.1 分析 API

#### POST /api/analysis/analyze

发起股票分析

**请求**
```json
{
    "stock_code": "000001",
    "market": "A股",
    "analysts": ["market", "fundamentals", "news", "social"],
    "deep_research": true,
    "trade_date": "2026-05-08"
}
```

**响应**
```json
{
    "task_id": "uuid-string",
    "status": "queued",
    "estimated_time": 300
}
```

#### GET /api/analysis/{task_id}/status

获取分析状态

**响应**
```json
{
    "task_id": "uuid-string",
    "status": "running",
    "progress": 45,
    "current_step": "市场分析师"
}
```

#### GET /api/analysis/{task_id}/result

获取分析结果

**响应**
```json
{
    "task_id": "uuid-string",
    "status": "completed",
    "result": {
        "company_of_interest": "平安银行",
        "market_report": "...",
        "fundamentals_report": "...",
        "news_report": "...",
        "sentiment_report": "...",
        "final_trade_decision": "...",
        "investment_plan": "..."
    },
    "performance_metrics": {
        "total_time": 120.5,
        "node_count": 15
    }
}
```

### 6.2 股票 API

#### GET /api/stocks/list

获取股票列表

**响应**
```json
{
    "stocks": [
        {
            "code": "000001",
            "name": "平安银行",
            "market": "深圳",
            "category": "深市主板"
        }
    ],
    "total": 5000
}
```

#### GET /api/stocks/{code}

获取股票详情

#### GET /api/stocks/{code}/quotes

获取行情数据

### 6.3 筛选 API

#### POST /api/screening/screen

股票筛选

**请求**
```json
{
    "conditions": [
        {"field": "pe", "operator": "<=", "value": 20},
        {"field": "pb", "operator": "<=", "value": 2},
        {"field": "dividend_yield", "operator": ">=", "value": 2}
    ],
    "order_by": "pe",
    "order": "asc",
    "limit": 100
}
```

### 6.4 WebSocket 通知

#### /api/ws/notifications/{user_id}

实时推送分析进度

**消息格式**
```json
{
    "type": "progress",
    "task_id": "uuid-string",
    "progress": 75,
    "current_step": "风险经理"
}
```

### 6.5 SSE 流

#### GET /api/stream/analysis/{task_id}

SSE 流式获取分析进度

**事件格式**
```
event: progress
data: {"progress": 25, "current_step": "市场分析师"}

event: progress
data: {"progress": 50, "current_step": "基本面分析师"}
```

---

## 7. 配置管理

### 7.1 环境变量配置

```bash
# .env 文件示例

# 服务配置
HOST=0.0.0.0
PORT=8000
DEBUG=false

# 数据库配置
MONGODB_HOST=localhost
MONGODB_PORT=27017
MONGODB_DATABASE=tradingagents

REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# LLM 配置
LLM_PROVIDER=deepseek
DEEPSEEK_API_KEY=sk-xxx
DEEPSEEK_BASE_URL=https://api.deepseek.com

# 数据源配置
TUSHARE_ENABLED=true
TUSHARE_TOKEN=xxx

# 代理配置
HTTP_PROXY=
HTTPS_PROXY=
NO_PROXY=localhost,127.0.0.1

# 调度配置
TIMEZONE=Asia/Shanghai
SYNC_STOCK_BASICS_CRON=0 6 * * *
```

### 7.2 配置桥接

```python
# app/core/config_bridge.py

def bridge_config_to_env():
    """将数据库配置同步到环境变量"""
    # 1. 从数据库加载 LLM 配置
    # 2. 写入环境变量
    # 3. 供 tradingagents 核心库使用
```

### 7.3 配置优先级

```
环境变量 (.env) > 数据库配置 > 默认值
```

### 7.4 LLM 配置模型

```python
# app/models/config.py

class LLMConfig(BaseModel):
    id: Optional[str] = None
    provider: str                          # 提供商
    model_name: str                        # 模型名称
    api_key: Optional[str] = None          # API 密钥
    backend_url: Optional[str] = None      # 自定义端点
    max_tokens: int = 4000                # 最大 Token
    temperature: float = 0.7              # 温度参数
    timeout: int = 180                    # 超时时间(秒)
    enabled: bool = True                  # 是否启用
    is_default: bool = False              # 是否默认
```

---

## 8. 依赖关系

### 8.1 Python 依赖

```toml
# pyproject.toml

[project]
dependencies = [
    # 后端框架
    "fastapi>=0.104.0",
    "uvicorn[standard]>=0.24.0",
    "pydantic>=2.0.0",
    
    # 数据库
    "motor>=3.3.0",        # 异步 MongoDB
    "pymongo>=4.0.0",
    "redis>=6.2.0",
    
    # AI/LLM
    "langchain-openai>=0.3.23",
    "langchain-google-genai>=2.1.12",
    "langchain-anthropic>=0.3.15",
    "langgraph>=0.4.8",
    "dashscope>=1.20.0",
    
    # 数据源
    "akshare>=1.17.86",
    "baostock>=0.8.8",
    "tushare>=1.4.21",
    "yfinance>=0.2.63",
    "finnhub-python>=2.4.23",
    
    # 任务调度
    "apscheduler>=3.10.0",
    
    # 其他
    "pandas>=2.3.0",
    "requests>=2.32.4",
]
```

### 8.2 模块依赖图

```
tradingagents/
│
├── graph/
│   └── trading_graph.py
│       ├── llm_clients/        # LLM 客户端
│       ├── agents/             # 智能体定义
│       ├── dataflows/          # 数据流
│       └── default_config.py   # 默认配置
│
├── llm_clients/
│   └── factory.py
│       ├── base_client.py      # 基础抽象
│       ├── openai_client.py    # OpenAI 兼容
│       ├── google_client.py    # Google AI
│       └── anthropic_client.py # Anthropic
│
├── agents/
│   ├── analysts/              # 分析师
│   ├── researchers/           # 研究员
│   ├── trader/                # 交易员
│   ├── risk_mgmt/             # 风险管理
│   ├── managers/               # 经理
│   └── utils/                 # 工具
│
└── dataflows/
    ├── interface.py
    ├── stock_data_service.py
    └── data_source_manager.py
         │
         └── constants/
             └── data_sources.py

app/
│
├── main.py
│   ├── routers/               # API 端点
│   ├── services/              # 业务逻辑
│   ├── models/                # Pydantic 模型
│   ├── core/                  # 核心配置
│   ├── worker/                # 后台任务
│   └── middleware/            # 中间件
│
└── services/
    └── config_service.py
         │
         └── tradingagents/config/
              ├── database_manager.py
              └── mongodb_storage.py
```

---

## 9. 运行指南

### 9.1 本地开发

#### 前置条件

- Python 3.10+
- MongoDB 4.4+
- Redis 6.0+
- Node.js 18+ (前端开发)

#### 安装依赖

```bash
# 安装 Python 依赖
pip install -r requirements.txt

# 或使用 uv (推荐)
uv sync
```

#### 配置环境

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 配置
vim .env
```

#### 启动服务

```bash
# 启动后端
python -m app.main

# 或使用 uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 启动前端 (另一个终端)
cd frontend
yarn install
yarn dev
```

### 9.2 Docker 部署

#### 构建镜像

```bash
# 构建后端镜像
docker build -f Dockerfile.backend -t tradingagents-backend:latest .

# 构建前端镜像
docker build -f Dockerfile.frontend -t tradingagents-frontend:latest .
```

#### 使用 Docker Compose

```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down
```

### 9.3 初始化数据

```bash
# 同步股票基础信息
python scripts/akshare_sync_optimized.py

# 同步历史数据
python scripts/sync_financial_data.py

# 创建默认管理员
python scripts/create_default_admin.py
```

### 9.4 API 文档

启动服务后访问:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 附录

### A. 关键配置项

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| `LLM_PROVIDER` | `deepseek` | LLM 提供商 |
| `MAX_DEBATE_ROUNDS` | `1` | 辩论轮次 |
| `MAX_RISK_DISCUSS_ROUNDS` | `1` | 风险讨论轮次 |
| `MONGODB_DATABASE` | `tradingagents` | 数据库名 |
| `TIMEZONE` | `Asia/Shanghai` | 时区 |

### B. 错误码

| 错误码 | 说明 |
|--------|------|
| `E1001` | LLM 配置错误 |
| `E2001` | 数据源不可用 |
| `E3001` | 分析超时 |
| `E4001` | 认证失败 |
| `E5001` | 数据库错误 |

### C. 日志级别

```python
# 设置日志级别
TRADINGAGENTS_LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR
```

### D. 许可证说明

- **Apache 2.0**: `tradingagents/` 核心框架（开源）
- **专有许可证**: `app/` 后端和 `frontend/` 前端（商业授权）

---

> **文档版本**: v1.0  
> **维护者**: TradingAgents-CN Team  
> **联系**: hsliup@163.com
