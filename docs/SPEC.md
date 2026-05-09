# AI 对比分析平台 - 规格说明书

## 1. 项目概述

### 1.1 项目背景

随着 AI 技术的快速发展，市面上涌现出众多 AI 相关产品和服务，主要分为三大类别：

- **AI Coding Plan**：智谱 GLM、MiniMax、Kimi、火山引擎方舟、阿里云百炼等平台提供的 AI 编程订阅套餐
- **AI IDE**：Trae、Qoder、CodeBuddy 等 AI 增强的集成开发环境
- **AI 大模型**：豆包（字节）、千问（阿里）、Kimi（月之暗面）等大语言模型服务

用户难以快速找到最适合自己的产品组合，需要一个统一的对比分析平台。

### 1.2 项目目标

开发一个 **AI 产品对比分析平台**，实现三大模块的对比分析：

- **数据采集**：通过爬虫自动采集 + 人工后台录入两种方式获取数据
- **数据管理**：提供后台管理界面，支持数据的增删改查和批量操作
- **数据展示**：提供直观的对比分析界面，帮助用户快速选择合适的产品

### 1.3 三大核心模块

| 模块          | 描述          | 代表产品                             |
| ----------- | ----------- | -------------------------------- |
| Coding Plan | AI 编程订阅套餐   | 智谱 GLM、MiniMax、Kimi、火山引擎方舟、阿里云百炼 |
| AI IDE      | AI 增强集成开发环境 | Trae（字节）、Qoder、CodeBuddy         |
| AI 大模型      | 大语言模型服务     | 豆包、千问（qwen）、Kimi                 |

***

## 2. 整体架构

### 2.1 系统架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                         前端展示层                               │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐            │
│   │  Coding Plan │  │    AI IDE    │  │  AI 大模型   │            │
│   │    对比页    │  │    对比页    │  │    对比页    │            │
│   └─────────────┘  └─────────────┘  └─────────────┘            │
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                         API 网关层                               │
│              /api/coding-plan  /api/ai-ide  /api/llm            │
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                         服务层                                   │
│   ┌─────────────┐  ┌─────────────�  ┌─────────────┐            │
│   │ CodingPlan  │  │    AIIDE     │    LLM      │            │
│   │   Service   │  │   Service    │   Service   │            │
│   └─────────────┘  └─────────────┘  └─────────────┘            │
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                         数据层                                   │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐            │
│   │  Platform   │  │   AIIDE    │  │    Model    │            │
│   │   Plan      │  │  Product   │  │   Provider  │            │
│   └─────────────┘  └─────────────┘  └─────────────┘            │
└─────────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────────┐
│                       爬虫 / 数据采集层                           │
│   ┌─────────────┐  ┌─────────────┐  ┌─────────────┐            │
│   │  厂商官网爬虫 │  │  官网爬虫   │  │  官网爬虫   │
│  (各 Coding Plan 页面) │  │            │  │            │      │            │
│   └─────────────┘  └─────────────┘  └─────────────┘            │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 模块划分

```
AI 对比分析平台
├── 模块一：Coding Plan 对比
│   ├── 平台：智谱 GLM、MiniMax、Kimi、火山引擎方舟、阿里云百炼、腾讯云
│   ├── 核心对比：价格、模型、用量限制、工具兼容性
│   └── 数据来源：各厂商官网（Coding Plan 订阅页面）
│
├── 模块二：AI IDE 对比
│   ├── 产品：Trae（字节）、Qoder、CodeBuddy
│   ├── 核心对比：功能特性、定价、支持的编程语言、集成能力
│   └── 数据来源：各产品官网
│
└── 模块三：AI 大模型对比
    ├── 提供商：豆包（字节）、千问（阿里）、Kimi（月之暗面）
    ├── 核心对比：模型能力、定价、上下文长度、API 稳定性
    └── 数据来源：各厂商官网、API 文档
```

***

## 3. 数据模型

### 3.1 实体关系总览

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  Category   │────▶│  Platform   │────▶│    Plan    │
│  (模块分类)  │     │   (平台)    │     │   (套餐)   │
└─────────────┘     └─────────────┘     └─────────────┘
                           │                   │
                           │                   │
                           ▼                   ▼
                    ┌─────────────┐     ┌─────────────┐
                    │   Model     │◀────│  PlanModel  │
                    │   (模型)    │     │ (套餐模型)  │
                    └─────────────┘     └─────────────┘
                           │
                           │
                           ▼
                    ┌─────────────┐
                    │   Feature   │
                    │   (特性)    │
                    └─────────────┘
```

### 3.2 模块分类 (Category)

| 字段            | 类型           | 描述                             |
| ------------- | ------------ | ------------------------------ |
| id            | INT          | 主键，自增                          |
| name          | VARCHAR(50)  | 模块名称（coding\_plan、ai\_ide、llm） |
| display\_name | VARCHAR(100) | 显示名称                           |
| description   | TEXT         | 模块描述                           |
| icon          | VARCHAR(255) | 图标 URL                         |
| sort\_order   | INT          | 排序权重                           |
| is\_active    | BOOLEAN      | 是否启用                           |
| created\_at   | DATETIME     | 创建时间                           |

### 3.3 平台 (Platform)

| 字段           | 类型           | 描述          |
| ------------ | ------------ | ----------- |
| id           | INT          | 主键，自增       |
| category\_id | INT          | 外键，关联模块分类   |
| name         | VARCHAR(50)  | 平台名称        |
| slug         | VARCHAR(50)  | URL 友好名称    |
| logo\_url    | VARCHAR(255) | 平台 Logo URL |
| website      | VARCHAR(255) | 官网地址        |
| description  | TEXT         | 平台简介        |
| sort\_order  | INT          | 排序权重        |
| is\_active   | BOOLEAN      | 是否上线展示      |
| created\_at  | DATETIME     | 创建时间        |
| updated\_at  | DATETIME     | 更新时间        |

### 3.4 套餐 (Plan)

| 字段                  | 类型            | 描述                                  |
| ------------------- | ------------- | ----------------------------------- |
| id                  | INT           | 主键，自增                               |
| platform\_id        | INT           | 外键，关联平台                             |
| name                | VARCHAR(100)  | 套餐名称                                |
| tier                | VARCHAR(20)   | 等级（starter、lite、plus、pro、max、ultra） |
| price\_monthly      | DECIMAL(10,2) | 月费价格（元）                             |
| price\_first\_month | DECIMAL(10,2) | 首月特惠价                               |
| price\_yearly       | DECIMAL(10,2) | 年费价格                                |
| prompt\_limit       | VARCHAR(50)   | 请求次数限制                              |
| weekly\_limit       | VARCHAR(50)   | 每周限制                                |
| monthly\_limit      | VARCHAR(50)   | 每月限制                                |
| description         | TEXT          | 套餐描述                                |
| is\_recommended     | BOOLEAN       | 是否推荐                                |
| is\_active          | BOOLEAN       | 是否上线展示                              |
| created\_at         | DATETIME      | 创建时间                                |
| updated\_at         | DATETIME      | 更新时间                                |

### 3.5 AI IDE 产品 (AIIDEProduct)

| 字段               | 类型            | 描述                               |
| ---------------- | ------------- | -------------------------------- |
| id               | INT           | 主键，自增                            |
| platform\_id     | INT           | 外键，关联平台                          |
| name             | VARCHAR(100)  | 产品名称                             |
| version          | VARCHAR(50)   | 版本号                              |
| pricing\_model   | VARCHAR(20)   | 定价模式（free、freemium、subscription） |
| price\_monthly   | DECIMAL(10,2) | 月费价格                             |
| price\_yearly    | DECIMAL(10,2) | 年费价格                             |
| description      | TEXT          | 产品描述                             |
| website          | VARCHAR(255)  | 官网地址                             |
| download\_url    | VARCHAR(255)  | 下载地址                             |
| logo\_url        | VARCHAR(255)  | Logo URL                         |
| screenshot\_urls | JSON          | 截图 URL 列表                        |
| is\_active       | BOOLEAN       | 是否上线展示                           |
| created\_at      | DATETIME      | 创建时间                             |
| updated\_at      | DATETIME      | 更新时间                             |

### 3.6 LLM 提供商 (LLMProvider)

| 字段              | 类型            | 描述                              |
| --------------- | ------------- | ------------------------------- |
| id              | INT           | 主键，自增                           |
| platform\_id    | INT           | 外键，关联平台                         |
| name            | VARCHAR(100)  | 提供商名称                           |
| model\_name     | VARCHAR(100)  | 模型名称                            |
| model\_type     | VARCHAR(50)   | 模型类型（embedding、chat、completion） |
| context\_length | INT           | 上下文长度（token）                    |
| pricing\_input  | DECIMAL(10,4) | 输入价格（元/千token）                  |
| pricing\_output | DECIMAL(10,4) | 输出价格（元/千token）                  |
| api\_endpoint   | VARCHAR(255)  | API 端点                          |
| api\_docs\_url  | VARCHAR(255)  | API 文档地址                        |
| is\_active      | BOOLEAN       | 是否上线展示                          |
| created\_at     | DATETIME      | 创建时间                            |
| updated\_at     | DATETIME      | 更新时间                            |

### 3.7 模型 (Model)

| 字段           | 类型           | 描述      |
| ------------ | ------------ | ------- |
| id           | INT          | 主键，自增   |
| platform\_id | INT          | 外键，关联平台 |
| name         | VARCHAR(100) | 模型名称    |
| description  | VARCHAR(255) | 模型描述    |
| is\_main     | BOOLEAN      | 是否为主力模型 |
| created\_at  | DATETIME     | 创建时间    |

### 3.8 套餐包含模型 (PlanModel)

| 字段        | 类型  | 描述      |
| --------- | --- | ------- |
| id        | INT | 主键，自增   |
| plan\_id  | INT | 外键，关联套餐 |
| model\_id | INT | 外键，关联模型 |

### 3.9 功能特性 (Feature)

| 字段             | 类型           | 描述                                        |
| -------------- | ------------ | ----------------------------------------- |
| id             | INT          | 主键，自增                                     |
| entity\_type   | VARCHAR(20)  | 关联实体类型（plan、aiide\_product、llm\_provider） |
| entity\_id     | INT          | 关联实体 ID                                   |
| feature\_key   | VARCHAR(50)  | 特性键值                                      |
| feature\_value | VARCHAR(255) | 特性值                                       |
| created\_at    | DATETIME     | 创建时间                                      |

**Coding Plan 常用特性键值：**

| 键值                   | 描述       |
| -------------------- | -------- |
| mcp\_support         | MCP 工具支持 |
| image\_understanding | 图像理解     |
| web\_search          | 联网搜索     |
| priority\_access     | 新模型优先访问  |
| peak\_priority       | 高峰优先保障   |
| annual\_discount     | 年付折扣     |

**AI IDE 常用特性键值：**

| 键值               | 描述        |
| ---------------- | --------- |
| languages        | 支持的编程语言数量 |
| completion       | 代码补全      |
| chat             | AI 对话功能   |
| refactor         | 代码重构      |
| debug\_assist    | 调试辅助      |
| git\_integration | Git 集成    |
| extension        | 扩展支持      |
| local\_model     | 本地模型支持    |

**LLM 常用特性键值：**

| 键值              | 描述      |
| --------------- | ------- |
| context\_length | 上下文长度   |
| multimodal      | 多模态支持   |
| function\_call  | 函数调用    |
| streaming       | 流式输出    |
| api\_stability  | API 稳定性 |

### 3.10 工具兼容性 (ToolCompatibility)

| 字段             | 类型           | 描述      |
| -------------- | ------------ | ------- |
| id             | INT          | 主键，自增   |
| platform\_id   | INT          | 外键，关联平台 |
| tool\_name     | VARCHAR(100) | 工具名称    |
| tool\_category | VARCHAR(50)  | 工具类别    |
| is\_supported  | BOOLEAN      | 是否支持    |
| note           | VARCHAR(255) | 备注说明    |
| created\_at    | DATETIME     | 创建时间    |

### 3.11 数据来源记录 (DataSource)

| 字段             | 类型           | 描述                         |
| -------------- | ------------ | -------------------------- |
| id             | INT          | 主键，自增                      |
| source\_type   | VARCHAR(20)  | 来源类型（crawler、manual）       |
| source\_url    | VARCHAR(255) | 来源 URL                     |
| category\_id   | INT          | 外键，关联模块分类                  |
| operator       | VARCHAR(50)  | 操作人                        |
| status         | VARCHAR(20)  | 状态（pending、success、failed） |
| error\_message | TEXT         | 错误信息                       |
| created\_at    | DATETIME     | 创建时间                       |
| updated\_at    | DATETIME     | 更新时间                       |

***

## 4. 模块一：Coding Plan

### 4.1 支持的平台

| 平台      | 官网                | Coding Plan 订阅页面       | 核心模型                   | 入门价格  |
| ------- | ----------------- | ---------------------- | ---------------------- | ----- |
| 智谱 GLM  | glm.cn            | glm.cn/coding          | GLM-5、GLM-4.7          | ¥49/月 |
| MiniMax | minimax.com       | minimax.com/coding     | M2.7、M2.7-highspeed    | ¥29/月 |
| Kimi    | moonshot.cn       | moonshot.cn/code       | Kimi K2.5              | ¥49/月 |
| 火山引擎方舟  | volcengine.com    | volcengine.com方舟       | Doubao-Seed-2.0-Code   | ¥40/月 |
| 阿里云百炼   | bailian.cn        | bailian.cn/code        | qwen3.5-plus、qwen3-max | ¥40/月 |
| 腾讯云     | cloud.tencent.com | cloud.tencent.com/code | HY 2.0                 | ¥40/月 |

### 4.2 核心对比维度

| 维度    | 描述            |
| ----- | ------------- |
| 价格    | 月费、首月特惠、年付价格  |
| 模型    | 主力模型、可用模型列表   |
| 用量限制  | 5小时限制、周限制、月限制 |
| 工具兼容性 | 支持的 AI 编程工具数量 |
| 特色功能  | MCP、图像理解、联网搜索 |

### 4.3 工具兼容性矩阵

| 工具          | 智谱 GLM | MiniMax | Kimi | 火山引擎方舟 | 阿里云百炼 |
| ----------- | ------ | ------- | ---- | ------ | ----- |
| Claude Code | ✓      | ✓       | —    | ✓      | ✓     |
| Cline       | ✓      | ✓       | —    | ✓      | ✓     |
| Cursor      | ✓      | ✓       | —    | ✓      | —     |
| Kilo Code   | ✓      | ✓       | —    | ✓      | —     |
| Roo Code    | ✓      | ✓       | —    | —      | —     |
| OpenCode    | ✓      | ✓       | —    | —      | —     |
| Codex CLI   | —      | ✓       | —    | ✓      | —     |

***

## 5. 模块二：AI IDE

### 5.1 支持的产品

| 产品        | 厂商   | 定价      | 核心特点             |
| --------- | ---- | ------- | ---------------- |
| Trae      | 字节跳动 | 免费 + 订阅 | 国产 AI IDE，集成豆包模型 |
| Qoder     | —    | —       | AI 编程助手          |
| CodeBuddy | —    | —       | AI 代码助手          |

### 5.2 核心对比维度

| 维度   | 描述                      |
| ---- | ----------------------- |
| 定价   | 免费/付费、订阅价格              |
| 功能特性 | 代码补全、AI 对话、代码重构、调试辅助    |
| 支持语言 | 编程语言支持范围                |
| 平台支持 | Windows、macOS、Linux、Web |
| 扩展生态 | VS Code 插件、扩展市场         |

### 5.3 功能对比

| 功能     | Trae | Qoder | CodeBuddy |
| ------ | ---- | ----- | --------- |
| 代码补全   | ✓    | ✓     | ✓         |
| AI 对话  | ✓    | ✓     | ✓         |
| 代码重构   | ✓    | —     | —         |
| 调试辅助   | ✓    | —     | —         |
| Git 集成 | ✓    | —     | —         |
| 本地模型   | —    | —     | —         |
| 扩展支持   | ✓    | —     | —         |

***

## 6. 模块三：AI 大模型

### 6.1 支持的提供商

| 提供商  | 厂商   | 核心模型                   | 定价方式       |
| ---- | ---- | ---------------------- | ---------- |
| 豆包   | 字节跳动 | Doubao-pro、Doubao-lite | 按 token 计费 |
| 千问   | 阿里云  | qwen-plus、qwen-max     | 按 token 计费 |
| Kimi | 月之暗面 | moonshot-v1-128k       | 按 token 计费 |

### 6.2 核心对比维度

| 维度      | 描述                    |
| ------- | --------------------- |
| 模型能力    | 上下文长度、推理能力、多模态支持      |
| 定价      | 输入/输出价格、并发限制          |
| API 稳定性 | 可用性、 SLA              |
| SDK 支持  | Python、Java、Go 等多语言支持 |

### 6.3 模型参数对比

| 模型               | 上下文长度 | 多模态 | 函数调用 | 流式输出 |
| ---------------- | ----- | --- | ---- | ---- |
| Doubao-pro       | 128K  | —   | ✓    | ✓    |
| qwen-plus        | 128K  | ✓   | ✓    | ✓    |
| moonshot-v1-128k | 128K  | —   | ✓    | ✓    |

***

## 7. 爬虫系统

### 7.1 爬虫架构

```
┌─────────────────────────────────────────────────────────────┐
│                      爬虫调度器 (Scheduler)                    │
│  - APScheduler 定时任务管理                                  │
│  - 任务队列与重试机制                                         │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────┐
│  Coding Plan  │   │    AI IDE     │   │  LLM Provider │
│   爬虫模块     │   │   爬虫模块     │   │   爬虫模块     │
├───────────────┤   ├───────────────┤   ├───────────────┤
│ - 智谱 GLM    │   │ - Trae 官网   │   │ - 豆包官网    │
│ - MiniMax     │   │ - Qoder 官网  │   │ - 千问官网    │
│ - Kimi        │   │ - CodeBuddy   │   │ - Kimi 官网   │
│ - 火山引擎方舟 │   │               │   │               │
│ - 阿里云百炼  │   │               │   │               │
│ - 腾讯云      │   │               │   │               │
│ - 人工录入    │   │               │   │               │
└───────────────┘   └───────────────┘   └───────────────┘
```

### 7.2 爬虫模块设计

#### 7.2.1 基础爬虫类 (BaseCrawler)

```python
class BaseCrawler:
    def __init__(self, source_url: str)
    def fetch_page(self, url: str) -> BeautifulSoup
    def parse(self, soup: BeautifulSoup) -> List[Dict]
    def save_data(self, data: List[Dict]) -> bool
    def run(self) -> CrawlerResult
```

#### 7.2.2 模块化爬虫

| 爬虫类            | 源网站               | 数据类型           |
| -------------- | ----------------- | -------------- |
| GLMCrawler     | glm.cn            | Coding Plan 数据 |
| MiniMaxCrawler | minimax.com       | Coding Plan 数据 |
| KimiCrawler    | moonshot.cn       | Coding Plan 数据 |
| VolcanoCrawler | volcengine.com    | Coding Plan 数据 |
| BailianCrawler | bailian.cn        | Coding Plan 数据 |
| TencentCrawler | cloud.tencent.com | Coding Plan 数据 |
| TraeCrawler    | trae.tech         | AI IDE 数据      |
| DoubaoCrawler  | volcengine.com    | LLM 数据         |
| QwenCrawler    | bailian.cn        | LLM 数据         |
| KimiLLMCrawler | moonshot.cn       | LLM 数据         |

### 7.3 反爬策略

| 策略            | 实现         |
| ------------- | ---------- |
| 请求间隔          | 3-5 秒随机间隔  |
| User-Agent 轮换 | 维护 UA 池    |
| 重试机制          | 失败自动重试 3 次 |
| 增量更新          | 仅爬取变化数据    |

### 7.4 定时任务

| 任务               | 周期      | 描述                  |
| ---------------- | ------- | ------------------- |
| Coding Plan 全量爬取 | 每日 3:00 | 爬取所有 Coding Plan 数据 |
| AI IDE 增量爬取      | 每日 3:30 | 爬取 AI IDE 数据        |
| LLM 增量爬取         | 每日 4:00 | 爬取 LLM 提供商数据        |
| 数据校验             | 每日 4:30 | 校验数据完整性             |

***

## 8. 后台管理系统

### 8.1 功能模块

```
后台管理
├── 仪表盘
│   └── 数据概览、统计图表
│
├── 模块一：Coding Plan
│   ├── 平台管理
│   ├── 套餐管理
│   └── 工具兼容性
│
├── 模块二：AI IDE
│   ├── 产品管理
│   └── 功能特性
│
├── 模块三：AI 大模型
│   ├── 提供商管理
│   └── 模型管理
│
├── 数据采集
│   ├── 手动触发爬虫
│   ├── 爬取历史
│   └── 人工录入
│
└── 系统设置
    ├── 爬虫调度配置
    └── 定时任务开关
```

### 8.2 API 接口设计

#### 模块一：Coding Plan

| 方法     | 路径                             | 描述     |
| ------ | ------------------------------ | ------ |
| GET    | /api/coding-plan/platforms     | 获取平台列表 |
| GET    | /api/coding-plan/platforms/:id | 获取平台详情 |
| POST   | /api/coding-plan/platforms     | 创建平台   |
| PUT    | /api/coding-plan/platforms/:id | 更新平台   |
| DELETE | /api/coding-plan/platforms/:id | 删除平台   |
| GET    | /api/coding-plan/plans         | 获取套餐列表 |
| GET    | /api/coding-plan/plans/:id     | 获取套餐详情 |
| POST   | /api/coding-plan/plans         | 创建套餐   |
| PUT    | /api/coding-plan/plans/:id     | 更新套餐   |
| DELETE | /api/coding-plan/plans/:id     | 删除套餐   |
| GET    | /api/coding-plan/comparison    | 获取对比数据 |

#### 模块二：AI IDE

| 方法     | 路径                       | 描述     |
| ------ | ------------------------ | ------ |
| GET    | /api/ai-ide/products     | 获取产品列表 |
| GET    | /api/ai-ide/products/:id | 获取产品详情 |
| POST   | /api/ai-ide/products     | 创建产品   |
| PUT    | /api/ai-ide/products/:id | 更新产品   |
| DELETE | /api/ai-ide/products/:id | 删除产品   |
| GET    | /api/ai-ide/comparison   | 获取对比数据 |

#### 模块三：AI 大模型

| 方法     | 路径                     | 描述      |
| ------ | ---------------------- | ------- |
| GET    | /api/llm/providers     | 获取提供商列表 |
| GET    | /api/llm/providers/:id | 获取提供商详情 |
| POST   | /api/llm/providers     | 创建提供商   |
| PUT    | /api/llm/providers/:id | 更新提供商   |
| DELETE | /api/llm/providers/:id | 删除提供商   |
| GET    | /api/llm/models        | 获取模型列表  |
| GET    | /api/llm/comparison    | 获取对比数据  |

#### 爬虫控制

| 方法   | 路径                                   | 描述      |
| ---- | ------------------------------------ | ------- |
| POST | /api/admin/crawler/trigger           | 手动触发爬虫  |
| POST | /api/admin/crawler/trigger/:category | 按模块触发爬虫 |
| GET  | /api/admin/crawler/status            | 获取爬虫状态  |
| GET  | /api/admin/crawler/history           | 获取爬取历史  |

***

## 9. 前端展示

### 9.1 页面结构

```
前端展示
├── 首页
│   ├── 模块导航（三大模块切换）
│   ├── 快速对比表格
│   └── 筛选器
│
├── Coding Plan 对比页
│   ├── 平台列表
│   ├── 套餐对比表格
│   └── 工具兼容性矩阵
│
├── AI IDE 对比页
│   ├── 产品列表
│   ├── 功能对比表格
│   └── 特性详情
│
├── AI 大模型对比页
│   ├── 提供商列表
│   ├── 模型对比表格
│   └── API 定价计算器
│
└── 后台管理
    └── 各模块管理界面
```

### 9.2 响应式设计

| 断点             | 布局        |
| -------------- | --------- |
| < 768px        | 移动端，卡片式展示 |
| 768px - 1024px | 平板，双列布局   |
| > 1024px       | 桌面端，表格对比  |

***

## 10. 技术栈

### 10.1 后端

| 技术                 | 用途      |
| ------------------ | ------- |
| Python 3.11+       | 编程语言    |
| FastAPI            | Web 框架  |
| SQLAlchemy         | ORM     |
| MySQL / PostgreSQL | 数据库     |
| BeautifulSoup4     | HTML 解析 |
| Requests / httpx   | HTTP 请求 |
| APScheduler        | 定时任务    |

### 10.2 前端

| 技术                | 用途      |
| ----------------- | ------- |
| HTML5 + CSS3      | 页面结构与样式 |
| Tailwind CSS      | 样式框架    |
| JavaScript (ES6+) | 交互逻辑    |
| Alpine.js / Vue 3 | 前端框架    |

***

## 11. 项目目录结构

```
ai-duibi/
├── docs/
│   └── SPEC.md               # 规格说明书
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models.py         # 数据模型
│   │   ├── schemas.py       # 数据校验
│   │   ├── crawler/          # 爬虫模块
│   │   │   ├── base.py
│   │   │   ├── coding_plan/
│   │   │   │   ├── iamle.py
│   │   │   │   └── codingplan.py
│   │   │   ├── ai_ide/
│   │   │   │   └── ...
│   │   │   └── llm/
│   │   │       └── ...
│   │   ├── api/              # API 接口
│   │   │   ├── coding_plan/
│   │   │   ├── ai_ide/
│   │   │   ├── llm/
│   │   │   └── admin/
│   │   ├── services/         # 业务服务
│   │   └── admin/            # 后台管理
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── templates/
│   ├── static/
│   └── vite.config.js
├── tests/
├── docker/
├── pyproject.toml
└── README.md
```

***

## 12. 开发计划

### 12.1 第一阶段：基础架构（1-2 周）

- [ ] 项目初始化
- [ ] 数据库设计与模型创建
- [ ] 基础 API 框架
- [ ] 前端页面框架

### 12.2 第二阶段：模块开发（3-4 周）

- [ ] Coding Plan 模块（平台、套餐、工具兼容性）
- [ ] AI IDE 模块（产品、功能特性）
- [ ] LLM 模块（提供商、模型）
- [ ] 爬虫系统开发

### 12.3 第三阶段：后台与采集（2-3 周）

- [ ] 后台管理系统
- [ ] 人工录入功能
- [ ] 定时任务配置

### 12.4 第四阶段：部署上线（1 周）

- [ ] Docker 容器化
- [ ] 生产环境部署

***

## 13. 验收标准

### 13.1 功能验收

| 模块          | 验收标准              |
| ----------- | ----------------- |
| Coding Plan | 可对比平台、套餐、价格、工具兼容性 |
| AI IDE      | 可对比产品、功能、定价       |
| LLM         | 可对比提供商、模型、API 价格  |
| 爬虫          | 可自动采集目标网站数据       |
| 后台          | 支持数据增删改查          |

### 13.2 非功能验收

| 指标    | 标准          |
| ----- | ----------- |
| 页面加载  | 首屏 < 2s     |
| 爬虫稳定性 | 连续运行 7 天无崩溃 |
| 数据准确率 | > 95%       |

